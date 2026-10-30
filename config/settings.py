import os
from datetime import timedelta
from pathlib import Path
from urllib.parse import urlsplit
import dj_database_url
from django.core.exceptions import ImproperlyConfigured
from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent.parent
# Never load a bundled development env or expose tracebacks on Vercel.
IS_VERCEL = os.environ.get("VERCEL") == "1" and os.environ.get("VERCEL_ENV") != "development"
if not IS_VERCEL:
    load_dotenv(BASE_DIR / ".env", override=False, encoding="utf-8-sig", interpolate=False)
DEBUG = not IS_VERCEL and os.environ.get("DJANGO_DEBUG", "0") == "1"
SECRET_KEY = os.environ.get("DJANGO_SECRET_KEY")
if not SECRET_KEY:
    if not DEBUG:
        raise ImproperlyConfigured("DJANGO_SECRET_KEY muhit o‘zgaruvchisini o‘rnating.")
    from django.core.management.utils import get_random_secret_key
    key_file = BASE_DIR / ".secret_key"
    if not key_file.exists():
        key_file.write_text(get_random_secret_key(), encoding="utf-8")
    SECRET_KEY = key_file.read_text(encoding="utf-8").strip()
ALLOWED_HOSTS = [host.strip() for host in os.environ.get(
    "DJANGO_ALLOWED_HOSTS", "buyurtma-crm.vercel.app" if IS_VERCEL else "127.0.0.1,localhost,testserver" if DEBUG else ""
).split(",") if host.strip()]
if IS_VERCEL and "buyurtma-crm.vercel.app" not in ALLOWED_HOSTS:
    ALLOWED_HOSTS.append("buyurtma-crm.vercel.app")
CSRF_TRUSTED_ORIGINS = [origin.strip() for origin in os.environ.get(
    "DJANGO_CSRF_TRUSTED_ORIGINS", ",".join(f"https://{host}" for host in ALLOWED_HOSTS) if not DEBUG else ""
).split(",") if origin.strip()]
if not DEBUG:
    if not ALLOWED_HOSTS or any("*" in host or host.startswith(".") or "/" in host for host in ALLOWED_HOSTS):
        raise ImproperlyConfigured("Production uchun aniq DJANGO_ALLOWED_HOSTS kiriting.")
    if any(urlsplit(origin).scheme != "https" or not urlsplit(origin).netloc or "*" in origin
           or urlsplit(origin).path not in ("", "/") for origin in CSRF_TRUSTED_ORIGINS):
        raise ImproperlyConfigured("Production CSRF originlari aniq HTTPS manzillar bo‘lishi kerak.")
    if len(SECRET_KEY) < 50 or SECRET_KEY.startswith("change-me"):
        raise ImproperlyConfigured("Production SECRET_KEY kamida 50 ta tasodifiy belgidan iborat bo‘lsin.")
INSTALLED_APPS = [
    "django.contrib.admin", "django.contrib.auth", "django.contrib.contenttypes",
    "django.contrib.sessions", "django.contrib.messages", "django.contrib.staticfiles", "axes", "orders",
]
MIDDLEWARE = [
    "config.middleware.HostValidationMiddleware",
    "django.middleware.security.SecurityMiddleware", "whitenoise.middleware.WhiteNoiseMiddleware",
    "config.middleware.ResponseSecurityMiddleware",
    "django.contrib.sessions.middleware.SessionMiddleware",
    "django.middleware.common.CommonMiddleware", "django.middleware.csrf.CsrfViewMiddleware",
    "django.contrib.auth.middleware.AuthenticationMiddleware", "django.contrib.messages.middleware.MessageMiddleware",
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
    "axes.middleware.AxesMiddleware",
]
ROOT_URLCONF = "config.urls"
TEMPLATES = [{"BACKEND": "django.template.backends.django.DjangoTemplates", "DIRS": [BASE_DIR / "templates"],
              "APP_DIRS": True, "OPTIONS": {"context_processors": [
                  "django.template.context_processors.request", "django.contrib.auth.context_processors.auth",
                  "django.contrib.messages.context_processors.messages"]}}]
WSGI_APPLICATION = "config.wsgi.application"
ASGI_APPLICATION = "config.asgi.application"
DATABASES = {"default": {"ENGINE": "django.db.backends.sqlite3", "NAME": BASE_DIR / "db.sqlite3"}}
if os.environ.get("DATABASE_URL"):
    try:
        database = dj_database_url.parse(os.environ["DATABASE_URL"], conn_max_age=0 if IS_VERCEL else 60,
                                        conn_health_checks=True)
    except (ValueError, KeyError):
        raise ImproperlyConfigured("DATABASE_URL formati noto‘g‘ri.") from None
    if database["ENGINE"] != "django.db.backends.postgresql":
        raise ImproperlyConfigured("DATABASE_URL PostgreSQL bazasiga ulanishi kerak.")
    database.setdefault("OPTIONS", {}).setdefault("connect_timeout", 10)
    if IS_VERCEL:
        database["OPTIONS"].setdefault("sslmode", "require")
    DATABASES = {"default": database}
elif os.environ.get("DB_ENGINE", "sqlite") == "postgresql":
    DATABASES = {"default": {
        "ENGINE": "django.db.backends.postgresql",
        "NAME": os.environ["POSTGRES_DB"], "USER": os.environ["POSTGRES_USER"],
        "PASSWORD": os.environ["POSTGRES_PASSWORD"],
        "HOST": os.environ.get("POSTGRES_HOST", "db"),
        "PORT": os.environ.get("POSTGRES_PORT", "5432"),
        "CONN_MAX_AGE": 0 if IS_VERCEL else 60, "CONN_HEALTH_CHECKS": True,
        "OPTIONS": {"connect_timeout": 10, "sslmode": os.environ.get("POSTGRES_SSLMODE", "require" if IS_VERCEL else "prefer")},
    }}
elif os.environ.get("DB_ENGINE", "sqlite") != "sqlite":
    raise ImproperlyConfigured("DB_ENGINE: sqlite yoki postgresql bo‘lishi kerak.")
if IS_VERCEL:
    database = DATABASES["default"]
    if database["ENGINE"] != "django.db.backends.postgresql":
        raise ImproperlyConfigured("Vercel uchun doimiy PostgreSQL DATABASE_URL kiriting; SQLite qo‘llanmaydi.")
    if database.get("OPTIONS", {}).get("sslmode") not in ("require", "verify-ca", "verify-full"):
        raise ImproperlyConfigured("Vercel PostgreSQL ulanishi TLS talab qiladi.")
AUTH_PASSWORD_VALIDATORS = [
    {"NAME": "django.contrib.auth.password_validation.UserAttributeSimilarityValidator"},
    {"NAME": "django.contrib.auth.password_validation.MinimumLengthValidator"},
    {"NAME": "django.contrib.auth.password_validation.CommonPasswordValidator"},
    {"NAME": "django.contrib.auth.password_validation.NumericPasswordValidator"},
]
LANGUAGE_CODE = "uz"
AUTHENTICATION_BACKENDS = ["axes.backends.AxesStandaloneBackend", "django.contrib.auth.backends.ModelBackend"]
AXES_FAILURE_LIMIT = 5
AXES_COOLOFF_TIME = timedelta(minutes=15)
AXES_LOCKOUT_PARAMETERS = ["ip_address", ["username", "ip_address"]]
AXES_RESET_ON_SUCCESS = True
AXES_RESET_COOL_OFF_ON_FAILURE_DURING_LOCKOUT = False
AXES_ENABLE_RETRY_AFTER_HEADER = True
AXES_LOCKOUT_TEMPLATE = "locked_out.html"
AXES_CLIENT_IP_CALLABLE = "config.security.client_ip"
AXES_SENSITIVE_PARAMETERS = ["username", "ip_address", "password", "csrfmiddlewaretoken"]
AXES_DISABLE_ACCESS_LOG = True
AXES_VERBOSE = False
TIME_ZONE = "Asia/Tashkent"
USE_I18N = True
USE_TZ = True
STATIC_URL = "/static/"
STATICFILES_DIRS = [BASE_DIR / "static"]
STATIC_ROOT = BASE_DIR / "staticfiles"
STORAGES = {
    "default": {"BACKEND": "django.core.files.storage.FileSystemStorage"},
    "staticfiles": {"BACKEND": "whitenoise.storage.CompressedManifestStaticFilesStorage"},
}
DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"
LOGIN_URL = "/kirish/"
# Local development opens directly; production requires a staff account.
REQUIRE_LOGIN = not DEBUG or os.environ.get("DJANGO_REQUIRE_LOGIN") == "1"
# Enable only behind a trusted proxy which overwrites X-Forwarded-Proto.
# The supplied Compose stack exposes Caddy only, never Gunicorn directly.
if IS_VERCEL or os.environ.get("DJANGO_TRUST_PROXY") == "1":
    SECURE_PROXY_SSL_HEADER = ("HTTP_X_FORWARDED_PROTO", "https")
TRUST_CADDY_CLIENT_IP = not IS_VERCEL and os.environ.get("DJANGO_TRUST_PROXY") == "1"
if not DEBUG:
    SESSION_COOKIE_SECURE = True
    CSRF_COOKIE_SECURE = True
    SECURE_SSL_REDIRECT = True
    SECURE_HSTS_SECONDS = int(os.environ.get("DJANGO_HSTS_SECONDS", "31536000"))
    SECURE_HSTS_INCLUDE_SUBDOMAINS = os.environ.get("DJANGO_HSTS_INCLUDE_SUBDOMAINS") == "1"
    SECURE_HSTS_PRELOAD = os.environ.get("DJANGO_HSTS_PRELOAD") == "1"
    SECURE_REDIRECT_EXEMPT = [r"healthz/$"]
    SESSION_COOKIE_NAME = "__Host-sessionid"
    CSRF_COOKIE_NAME = "__Host-csrftoken"
X_FRAME_OPTIONS = "DENY"
DATA_UPLOAD_MAX_MEMORY_SIZE = 1024 * 1024
SESSION_COOKIE_HTTPONLY = True
CSRF_COOKIE_HTTPONLY = True
SESSION_COOKIE_SAMESITE = "Lax"
CSRF_COOKIE_SAMESITE = "Lax"
SESSION_COOKIE_AGE = 8 * 60 * 60
SESSION_EXPIRE_AT_BROWSER_CLOSE = True
SECURE_CONTENT_TYPE_NOSNIFF = True
SECURE_REFERRER_POLICY = "same-origin"
LOGGING = {
    "version": 1, "disable_existing_loggers": False,
    "handlers": {"console": {"class": "logging.StreamHandler"}},
    "root": {"handlers": ["console"], "level": "INFO"},
    "loggers": {
        "django": {"handlers": ["console"], "level": "INFO", "propagate": False},
        "axes": {"handlers": ["console"], "level": "WARNING", "propagate": False},
    },
}

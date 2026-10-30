"""Read-only smoke test with production settings; no socket, no user DB writes."""
import os
from pathlib import Path
import secrets
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
os.environ.update({
    "DJANGO_SETTINGS_MODULE": "config.settings", "DJANGO_DEBUG": "0",
    "DJANGO_SECRET_KEY": secrets.token_urlsafe(64), "DB_ENGINE": "sqlite",
    "DJANGO_ALLOWED_HOSTS": "production.test", "DJANGO_REQUIRE_LOGIN": "0",
    "DJANGO_CSRF_TRUSTED_ORIGINS": "https://production.test", "DJANGO_TRUST_PROXY": "1",
    "DJANGO_HSTS_INCLUDE_SUBDOMAINS": "1", "DJANGO_HSTS_PRELOAD": "1",
})

import django
django.setup()
from django.conf import settings
from django.core.management import call_command
from django.contrib.staticfiles.storage import staticfiles_storage
from django.test import Client

call_command("check", deploy=True, fail_level="WARNING")
client = Client(HTTP_HOST="production.test")
assert settings.REQUIRE_LOGIN, "Production login cannot be disabled"
assert client.get("/").status_code == 301
assert client.get("/", HTTP_X_FORWARDED_PROTO="https").status_code == 302
response = client.get("/kirish/", HTTP_X_FORWARDED_PROTO="https")
assert response.status_code == 200
assert response.cookies[settings.CSRF_COOKIE_NAME]["secure"]
assert "max-age=" in response["Strict-Transport-Security"]
for asset in ("app.css", "responsive.css", "app.js"):
    url = staticfiles_storage.url(asset)
    response = client.get(url, HTTP_X_FORWARDED_PROTO="https", HTTP_ACCEPT_ENCODING="gzip")
    assert response.status_code == 200, (asset, response.status_code)
    assert "immutable" in response["Cache-Control"], (asset, response["Cache-Control"])
    response.close()
assert client.get("/api/data/", HTTP_X_FORWARDED_PROTO="https").status_code == 401
assert client.get("/healthz/").status_code == 200
print("Production smoke: HTTPS, proxy, staff login, secure CSRF cookie, static cache and database readiness OK.")

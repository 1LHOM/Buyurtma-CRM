"""Explicit loopback HTTP profile; DEBUG=False, login required."""
from .settings import *  # noqa: F403
from django.core.exceptions import ImproperlyConfigured

if IS_VERCEL:  # noqa: F405
    raise ImproperlyConfigured("settings_local Vercel uchun ishlatilmaydi.")
DEBUG = False
ALLOWED_HOSTS = ["127.0.0.1", "localhost", "testserver"]
SECURE_SSL_REDIRECT = False
SECURE_HSTS_SECONDS = 0
SECURE_PROXY_SSL_HEADER = None
TRUST_CADDY_CLIENT_IP = False
SESSION_COOKIE_SECURE = False
CSRF_COOKIE_SECURE = False
SESSION_COOKIE_NAME = "sessionid"
CSRF_COOKIE_NAME = "csrftoken"
REQUIRE_LOGIN = True

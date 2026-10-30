from ipaddress import ip_address
from django.conf import settings


def client_ip(request):
    """Trust only platform-overwritten IPs, not browser-supplied forwarded headers."""
    candidate = request.META.get("REMOTE_ADDR", "")
    if settings.IS_VERCEL:
        candidate = request.META.get("HTTP_X_VERCEL_FORWARDED_FOR", candidate)
    elif getattr(settings, "TRUST_CADDY_CLIENT_IP", False):
        candidate = request.META.get("HTTP_X_REAL_IP", candidate)
    try:
        return str(ip_address(candidate.strip()))
    except ValueError:
        return "0.0.0.0"

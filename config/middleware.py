class HostValidationMiddleware:
    """Validate every URL, including health/static routes and HTTPS redirects."""
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        request.get_host()
        return self.get_response(request)


class ResponseSecurityMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        response = self.get_response(request)
        response.setdefault("Content-Security-Policy", (
            "default-src 'self'; script-src 'self'; style-src 'self' 'unsafe-inline'; "
            "img-src 'self' data:; font-src 'self'; connect-src 'self'; "
            "object-src 'none'; base-uri 'none'; frame-ancestors 'none'; form-action 'self'"
        ))
        response.setdefault("Permissions-Policy", "camera=(), microphone=(), geolocation=()")
        response["Cache-Control"] = "no-store, private"
        if response.status_code == 429 and request.path in ("/kirish/", "/admin/login/"):
            response.setdefault("Retry-After", "900")
        return response

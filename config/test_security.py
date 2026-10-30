from django.conf import settings
from django.contrib.auth import get_user_model
from django.test import TestCase, SimpleTestCase, Client, RequestFactory, override_settings
from django.urls import path
from .security import client_ip


def error_view(request):
    raise RuntimeError("fake-internal-secret-that-must-not-be-visible")


urlpatterns = [path("test-error/", error_view)]


@override_settings(DEBUG=False, REQUIRE_LOGIN=True, SECURE_SSL_REDIRECT=True, ALLOWED_HOSTS=["testserver"],
                   SESSION_COOKIE_SECURE=True, CSRF_COOKIE_SECURE=True,
                   SESSION_COOKIE_NAME="__Host-sessionid", CSRF_COOKIE_NAME="__Host-csrftoken")
class AuthenticationSecurityTests(TestCase):
    def setUp(self):
        self.user = get_user_model().objects.create_user("security-staff", password="Safe-test-password-839!", is_staff=True)

    def test_secure_login_csrf_and_external_redirect_rejection(self):
        client = Client(enforce_csrf_checks=True)
        page = client.get("/kirish/", secure=True)
        cookie = page.cookies[settings.CSRF_COOKIE_NAME]
        self.assertTrue(cookie["httponly"])
        self.assertTrue(cookie["secure"])
        body = {"username": self.user.username, "password": "Safe-test-password-839!",
                "next": "https://attacker.invalid/", "csrfmiddlewaretoken": cookie.value}
        response = client.post("/kirish/", body, secure=True, HTTP_ORIGIN="https://testserver")
        self.assertEqual(response.status_code, 302)
        self.assertEqual(response["Location"], "/")
        cookie = response.cookies[settings.SESSION_COOKIE_NAME]
        self.assertTrue(cookie["secure"])
        self.assertTrue(cookie["httponly"])
        self.assertEqual(cookie["samesite"], "Lax")
        self.assertEqual(client.get("/api/data/", secure=True).status_code, 200)
        self.assertEqual(client.post("/chiqish/", secure=True).status_code, 403)

    def test_five_failed_attempts_lock_ip_and_return_retry_after(self):
        for _ in range(5):
            response = self.client.post("/kirish/", {"username": self.user.username, "password": "wrong"}, secure=True)
        self.assertEqual(response.status_code, 429)
        self.assertIn("Retry-After", response)
        self.assertNotContains(response, self.user.username, status_code=429)
        response = self.client.post("/admin/login/", {"username": self.user.username, "password": "Safe-test-password-839!"}, secure=True)
        self.assertEqual(response.status_code, 429)
        response = self.client.post("/kirish/", {"username": self.user.username, "password": "Safe-test-password-839!"},
                                    secure=True, REMOTE_ADDR="192.0.2.4")
        self.assertEqual(response.status_code, 302)

    def test_bad_host_hidden_traceback_and_security_headers(self):
        for url in ("/", "/healthz/", "/static/app.css"):
            response = self.client.get(url, HTTP_HOST="attacker.invalid", secure=True)
            self.assertEqual(response.status_code, 400)
            self.assertNotContains(response, "DisallowedHost", status_code=400)
            self.assertNotContains(response, "Traceback", status_code=400)
        response = self.client.get("/kirish/", secure=True)
        self.assertIn("frame-ancestors 'none'", response["Content-Security-Policy"])
        self.assertEqual(response["X-Frame-Options"], "DENY")
        self.assertIn("no-store", response["Cache-Control"])
        self.assertEqual(response["X-Content-Type-Options"], "nosniff")
        self.assertEqual(response["Referrer-Policy"], "same-origin")

    @override_settings(ROOT_URLCONF=__name__)
    def test_server_error_does_not_expose_exception(self):
        client = Client(raise_request_exception=False)
        with self.assertLogs("django.request", level="ERROR"):
            response = client.get("/test-error/", secure=True)
        self.assertEqual(response.status_code, 500)
        self.assertNotContains(response, "fake-internal-secret", status_code=500)
        self.assertNotContains(response, "Traceback", status_code=500)


class ProxyIPTests(SimpleTestCase):
    def test_vercel_metadata_installs_the_same_runtime_dependencies(self):
        import tomllib
        from pathlib import Path
        from packaging.requirements import Requirement
        root = Path(__file__).resolve().parent.parent
        metadata = tomllib.loads((root / "pyproject.toml").read_text(encoding="utf-8"))
        requirements = (root / "requirements.txt").read_text(encoding="utf-8").splitlines()
        self.assertEqual({str(Requirement(item)) for item in requirements if item.strip() and not item.startswith("#")},
                         {str(Requirement(item)) for item in metadata["project"]["dependencies"]})

    @override_settings(IS_VERCEL=False, TRUST_CADDY_CLIENT_IP=False)
    def test_untrusted_forwarded_headers_cannot_bypass_lockout(self):
        request = RequestFactory().get("/", REMOTE_ADDR="192.0.2.1", HTTP_X_FORWARDED_FOR="198.51.100.1",
                                       HTTP_X_REAL_IP="198.51.100.2", HTTP_X_VERCEL_FORWARDED_FOR="198.51.100.3")
        self.assertEqual(client_ip(request), "192.0.2.1")

    @override_settings(IS_VERCEL=True)
    def test_vercel_uses_only_platform_overwritten_header(self):
        request = RequestFactory().get("/", HTTP_X_VERCEL_FORWARDED_FOR="192.0.2.8", HTTP_X_FORWARDED_FOR="198.51.100.1")
        self.assertEqual(client_ip(request), "192.0.2.8")
        request.META["HTTP_X_VERCEL_FORWARDED_FOR"] = "spoofed, invalid"
        self.assertEqual(client_ip(request), "0.0.0.0")


class FinancialAdminTests(TestCase):
    def test_admin_cannot_reduce_price_below_recorded_payments(self):
        from orders.models import Customer, Service, Order
        from orders.admin import OrderAdminForm
        from django.utils import timezone
        customer = Customer.objects.create(name="Admin Test", phone="+998901234555")
        service = Service.objects.create(name="Xizmat", price=100)
        order = Order.objects.create(customer=customer, service=service, price=100,
                                     amount_paid=80, deadline=timezone.now())
        body = {"customer": customer.pk, "service": service.pk, "price": 50,
                "deadline": "2026-11-01 12:00", "status": "received", "amount_paid": 80}
        form = OrderAdminForm(body, instance=order)
        self.assertFalse(form.is_valid())
        self.assertIn("price", form.errors)

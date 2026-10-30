import json
import os
from pathlib import Path
import subprocess
import sys
from unittest.mock import patch

from django.db import OperationalError
from django.test import SimpleTestCase, TestCase, override_settings
from django.core.management import call_command
from django.contrib.auth import get_user_model
from django.utils import timezone
from tempfile import TemporaryDirectory
from io import StringIO
from orders.models import Customer, Service, Order, Payment


class DeploymentSettingsTests(SimpleTestCase):
    def settings_process(self, **changes):
        clean_env = {key: value for key, value in os.environ.items()
                     if not key.startswith(("DJANGO_", "POSTGRES_", "VERCEL", "DB_")) and key != "DATABASE_URL"}
        env = {**clean_env, "DJANGO_DEBUG": "0", "DJANGO_SECRET_KEY": "test-production-secret-" * 4,
               "DJANGO_ALLOWED_HOSTS": "orders.example.uz", "DJANGO_REQUIRE_LOGIN": "0",
               "DB_ENGINE": "sqlite", **changes}
        return subprocess.run(
            [sys.executable, "-c", "import django,json; django.setup(); from django.conf import settings as s; "
             "print(json.dumps({'login':s.REQUIRE_LOGIN,'debug':s.DEBUG,'db':s.DATABASES['default']['ENGINE'],"
             "'hosts':s.ALLOWED_HOSTS,'ssl':s.DATABASES['default'].get('OPTIONS',{}).get('sslmode'),"
             "'age':s.DATABASES['default'].get('CONN_MAX_AGE'), 'proxy':getattr(s,'SECURE_PROXY_SSL_HEADER',None)}))"],
            cwd=Path(__file__).resolve().parent.parent,
            env={**env, "DJANGO_SETTINGS_MODULE": "config.settings"}, capture_output=True, text=True,
        )

    def test_production_cannot_disable_authentication(self):
        result = self.settings_process()
        self.assertEqual(result.returncode, 0, result.stderr)
        data = json.loads(result.stdout)
        self.assertTrue(data["login"])
        self.assertFalse(data["debug"])
        self.assertEqual(data["db"], "django.db.backends.sqlite3")

    def test_production_rejects_missing_or_wildcard_hosts_and_weak_secret(self):
        for changes in ({"DJANGO_ALLOWED_HOSTS": ""}, {"DJANGO_ALLOWED_HOSTS": "*"},
                        {"DJANGO_SECRET_KEY": "short"}):
            with self.subTest(changes=list(changes)):
                self.assertNotEqual(self.settings_process(**changes).returncode, 0)

    def test_postgresql_settings(self):
        result = self.settings_process(DB_ENGINE="postgresql", POSTGRES_DB="test", POSTGRES_USER="test",
                                       POSTGRES_PASSWORD="test", POSTGRES_HOST="db")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(json.loads(result.stdout)["db"], "django.db.backends.postgresql")

    def test_vercel_forces_debug_off_and_exact_production_host(self):
        result = self.settings_process(VERCEL="1", VERCEL_ENV="production", DJANGO_DEBUG="1",
                                       DJANGO_ALLOWED_HOSTS="", DATABASE_URL="postgresql://user:fake@db.test/crm")
        self.assertEqual(result.returncode, 0, result.stderr)
        data = json.loads(result.stdout)
        self.assertFalse(data["debug"])
        self.assertTrue(data["login"])
        self.assertEqual(data["hosts"], ["buyurtma-crm.vercel.app"])
        self.assertEqual(data["ssl"], "require")
        self.assertEqual(data["age"], 0)
        self.assertEqual(data["proxy"], ["HTTP_X_FORWARDED_PROTO", "https"])

    def test_vercel_rejects_ephemeral_sqlite_and_disabled_database_tls(self):
        for url in ("", "sqlite:///db.sqlite3", "postgresql://user:fake@db.test/crm?sslmode=disable"):
            with self.subTest(url=url):
                result = self.settings_process(VERCEL="1", VERCEL_ENV="production", DATABASE_URL=url)
                self.assertNotEqual(result.returncode, 0)

    def test_rejects_platform_wildcard_and_insecure_csrf(self):
        for changes in ({"DJANGO_ALLOWED_HOSTS": ".vercel.app"},
                        {"DJANGO_CSRF_TRUSTED_ORIGINS": "http://orders.example.uz"}):
            self.assertNotEqual(self.settings_process(**changes).returncode, 0)


@override_settings(DEBUG=False, REQUIRE_LOGIN=True, SECURE_SSL_REDIRECT=True,
                   SECURE_REDIRECT_EXEMPT=[r"healthz/$"], ALLOWED_HOSTS=["testserver"])
class ProductionHTTPTests(TestCase):
    def test_https_redirect_and_private_data_protection(self):
        self.assertEqual(self.client.get("/").status_code, 301)
        self.assertRedirects(self.client.get("/", secure=True), "/kirish/?next=/", fetch_redirect_response=False)
        response = self.client.get("/api/data/", secure=True)
        self.assertEqual(response.status_code, 401)
        self.assertIn("no-store", response["Cache-Control"])
        self.assertEqual(self.client.get("/hisobot.csv", secure=True).status_code, 302)
        self.assertEqual(self.client.get("/kirish/", secure=True).status_code, 200)

    def test_readiness_without_login_or_https_and_no_cache(self):
        response = self.client.get("/healthz/")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json(), {"status": "ok"})
        self.assertIn("no-store", response["Cache-Control"])

    def test_database_outage_returns_no_exception_details(self):
        with patch("config.health.connection.cursor", side_effect=OperationalError("private-db-password")):
            with self.assertLogs("config.health", level="ERROR"):
                response = self.client.get("/healthz/")
        self.assertEqual(response.status_code, 503)
        self.assertEqual(response.json(), {"status": "unavailable"})


class TransferExportTests(TestCase):
    def test_export_restore_preserves_orders_payments_and_staff(self):
        customer = Customer.objects.create(name="Ko‘chirilgan Mijoz", phone="+998901112233")
        service = Service.objects.create(name="Test xizmat", icon="monitor", price=100)
        order = Order.objects.create(customer=customer, service=service, service_name="Maxsus xizmat",
                                     price=100, deadline=timezone.now(), amount_paid=30)
        payment = Payment.objects.create(order=order, amount=30)
        staff = get_user_model().objects.create_user("transfer-staff", password="test-strong-password", is_staff=True)
        password_hash = staff.password
        backup_directory = Path(__file__).resolve().parent.parent / "backups"
        backup_directory.mkdir(exist_ok=True)
        with TemporaryDirectory(dir=backup_directory) as directory:
            target = Path(directory) / "transfer.json"
            call_command("export_production", output=str(target), stdout=StringIO())
            self.assertTrue(target.is_file())
            from django.core.management.base import CommandError
            with self.assertRaises(CommandError):
                call_command("export_production", output=str(target), stdout=StringIO())
            Order.objects.all().delete()
            Customer.objects.all().delete()
            Service.objects.all().delete()
            staff.delete()
            call_command("loaddata", str(target), verbosity=0)
        restored = Order.objects.get(pk=order.pk)
        self.assertEqual(restored.amount_paid, 30)
        self.assertEqual(restored.customer.name, customer.name)
        self.assertEqual(restored.service_name, "Maxsus xizmat")
        self.assertEqual(Payment.objects.get(pk=payment.pk).created_at, payment.created_at)
        self.assertEqual(Payment.objects.get(pk=payment.pk).amount, 30)
        restored_staff = get_user_model().objects.get(username="transfer-staff")
        self.assertTrue(restored_staff.is_staff)
        self.assertEqual(restored_staff.password, password_hash)

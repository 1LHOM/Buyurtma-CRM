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
        env = {**os.environ, "DJANGO_DEBUG": "0", "DJANGO_SECRET_KEY": "test-production-secret-" * 4,
               "DJANGO_ALLOWED_HOSTS": "orders.example.uz", "DJANGO_REQUIRE_LOGIN": "0",
               "DB_ENGINE": "sqlite", **changes}
        return subprocess.run(
            [sys.executable, "-c", "import django,json; django.setup(); from django.conf import settings as s; "
             "print(json.dumps({'login':s.REQUIRE_LOGIN,'debug':s.DEBUG,'db':s.DATABASES['default']['ENGINE']}))"],
            cwd=Path(__file__).resolve().parent.parent,
            env={**env, "DJANGO_SETTINGS_MODULE": "config.settings"}, capture_output=True, text=True,
        )

    def test_production_cannot_disable_authentication(self):
        result = self.settings_process()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(json.loads(result.stdout), {"login": True, "debug": False, "db": "django.db.backends.sqlite3"})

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

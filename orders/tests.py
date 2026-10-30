import json
from django.contrib.auth import get_user_model
from django.test import Client, TestCase, override_settings
from .models import Customer, Order, Service, Payment

@override_settings(REQUIRE_LOGIN=False, SECURE_SSL_REDIRECT=False, CSRF_COOKIE_NAME="csrftoken", CSRF_COOKIE_SECURE=False)
class OrderWorkflowTests(TestCase):
    def setUp(self):
        self.service = Service.objects.create(name="Windows o‘rnatish", price=120000, icon="monitor")
        self.payload = {"name": "Test Mijoz", "phone": "+998 90 123 45 67", "service": self.service.pk,
                        "price": 120000, "deadline": "2026-11-01T16:00", "status": "received", "paid": False, "note": "Sinov"}

    def create(self, **changes):
        return self.client.post("/api/orders/", json.dumps({**self.payload, **changes}), content_type="application/json")

    def test_full_order_workflow_and_customer_reuse(self):
        response = self.create()
        self.assertEqual(response.status_code, 201)
        pk = response.json()["order"]["id"]
        self.assertEqual(Order.objects.get(pk=pk).customer.phone, "+998901234567")
        self.assertEqual(self.client.get("/api/data/").json()["orders"][0]["number"], pk + 1047)
        edited = {**self.payload, "status": "completed", "paid": True, "price": 150000}
        response = self.client.put(f"/api/orders/{pk}/", json.dumps(edited), content_type="application/json")
        self.assertEqual(response.status_code, 200)
        order = Order.objects.get(pk=pk)
        self.assertEqual(order.status, "completed")
        self.assertTrue(order.paid)
        self.assertIsNotNone(order.paid_at)
        paid_at = order.paid_at
        self.client.put(f"/api/orders/{pk}/", json.dumps(edited), content_type="application/json")
        self.assertEqual(Order.objects.get(pk=pk).paid_at, paid_at)
        self.assertEqual(self.create().status_code, 201)
        self.assertEqual(Customer.objects.count(), 1)
        self.assertEqual(self.client.delete(f"/api/orders/{pk}/").status_code, 200)
        self.assertEqual(Order.objects.count(), 1)

    def test_invalid_input_does_not_write_customers_or_orders(self):
        for changes in [{"phone": "123"}, {"price": -1}, {"status": "invalid"}, {"service": 99999},
                        {"deadline": "bad-date"}, {"name": ""}, {"paid": "false"}]:
            with self.subTest(changes=changes):
                self.assertEqual(self.create(**changes).status_code, 400)
        self.assertEqual(Order.objects.count(), 0)
        self.assertEqual(Customer.objects.count(), 0)

    def test_bad_json_and_http_methods(self):
        self.assertEqual(self.client.post("/api/orders/", "{", content_type="application/json").status_code, 400)
        self.assertEqual(self.client.post("/api/orders/", "[]", content_type="application/json").status_code, 400)
        self.assertEqual(self.client.get("/api/orders/").status_code, 405)
        self.assertEqual(self.client.delete("/api/orders/9999/").status_code, 404)

    def test_csv_export_blocks_spreadsheet_formula_injection(self):
        self.create(name="=HYPERLINK(test)", note="@SUM(1+1)")
        response = self.client.get("/hisobot.csv")
        self.assertEqual(response.status_code, 200)
        text = response.content.decode("utf-8-sig")
        self.assertIn("'=HYPERLINK(test)", text)
        self.assertIn("'@SUM(1+1)", text)
        self.assertIn("'+998901234567", text)

    def test_csrf_is_enforced_and_valid_token_works(self):
        client = Client(enforce_csrf_checks=True)
        self.assertEqual(client.post("/api/orders/", json.dumps(self.payload), content_type="application/json").status_code, 403)
        self.assertEqual(client.get("/").status_code, 200)
        token = client.cookies["csrftoken"].value
        self.assertEqual(client.post("/api/orders/", json.dumps(self.payload), content_type="application/json", HTTP_X_CSRFTOKEN=token).status_code, 201)

    def test_payment_cancellation_resets_timestamp(self):
        pk = self.create(paid=True).json()["order"]["id"]
        self.client.put(f"/api/orders/{pk}/", json.dumps(self.payload), content_type="application/json")
        self.assertIsNone(Order.objects.get(pk=pk).paid_at)

    def test_failed_edit_does_not_change_existing_customer(self):
        pk = self.create().json()["order"]["id"]
        self.client.put(f"/api/orders/{pk}/", json.dumps({**self.payload, "name": "Changed", "price": -1}), content_type="application/json")
        self.assertEqual(Customer.objects.get().name, self.payload["name"])

    def test_customer_can_be_added_without_order_and_reused(self):
        response = self.client.post("/api/customers/", json.dumps({"name": "  Yangi   Mijoz ", "phone": "+998 (90) 123-45-67"}), content_type="application/json")
        self.assertEqual(response.status_code, 201)
        customer = response.json()["customer"]
        self.assertEqual(customer["name"], "Yangi Mijoz")
        self.assertEqual(customer["phone"], "+998901234567")
        self.assertEqual(Order.objects.count(), 0)
        self.assertIn(customer, self.client.get("/api/data/").json()["customers"])
        self.assertEqual(self.create().status_code, 201)
        self.assertEqual(Customer.objects.count(), 1)
        self.assertEqual(Order.objects.get().customer_id, customer["id"])

    def test_customer_validation_and_duplicate_phone(self):
        def post(body):
            return self.client.post("/api/customers/", json.dumps(body), content_type="application/json")
        for body in [{"name": "", "phone": "+998901234567"}, {"name": "Test", "phone": "123"}, []]:
            self.assertEqual(post(body).status_code, 400)
        self.assertEqual(Customer.objects.count(), 0)
        self.assertEqual(post({"name": "Original", "phone": "+998901234567"}).status_code, 201)
        duplicate = post({"name": "Changed", "phone": "+998 90 123 45 67"})
        self.assertEqual(duplicate.status_code, 400)
        self.assertIn("phone", duplicate.json()["errors"])
        self.assertEqual(Customer.objects.get().name, "Original")
        self.assertEqual(self.client.get("/api/customers/").status_code, 405)

    def test_customer_creation_has_csrf_and_access_protection(self):
        payload = json.dumps({"name": "New Customer", "phone": "+998901234567"})
        client = Client(enforce_csrf_checks=True)
        self.assertEqual(client.post("/api/customers/", payload, content_type="application/json").status_code, 403)
        with override_settings(REQUIRE_LOGIN=True):
            self.assertEqual(self.client.post("/api/customers/", payload, content_type="application/json").status_code, 401)

    @override_settings(REQUIRE_LOGIN=True)
    def test_staff_access_for_dashboard_api_and_export(self):
        self.assertEqual(self.client.get("/").status_code, 302)
        self.assertEqual(self.client.get("/api/data/").status_code, 401)
        self.assertEqual(self.create().status_code, 401)
        self.assertEqual(self.client.get("/hisobot.csv").status_code, 302)
        user = get_user_model().objects.create_user(username="worker", password="test-only-password")
        self.client.force_login(user)
        self.assertEqual(self.client.get("/").status_code, 403)
        self.assertEqual(self.client.get("/api/data/").status_code, 401)
        user.is_staff = True
        user.save()
        self.assertEqual(self.client.get("/").status_code, 200)
        self.assertEqual(self.create().status_code, 201)

    def test_customer_edit_updates_linked_orders(self):
        self.create()
        customer = Customer.objects.get()
        response = self.client.put(f"/api/customers/{customer.pk}/", json.dumps({"name": "Updated Name", "phone": "+998 91 111 22 33"}), content_type="application/json")
        self.assertEqual(response.status_code, 200)
        order = self.client.get("/api/data/").json()["orders"][0]
        self.assertEqual(order["name"], "Updated Name")
        self.assertEqual(order["phone"], "+998911112233")

    def test_customer_edit_rejects_duplicate_and_invalid_values(self):
        a = Customer.objects.create(name="First", phone="+998901111111")
        b = Customer.objects.create(name="Second", phone="+998902222222")
        for body in [{"name": "Changed", "phone": b.phone}, {"name": "", "phone": a.phone}, {"name": "Changed", "phone": "bad"}, []]:
            response = self.client.put(f"/api/customers/{a.pk}/", json.dumps(body), content_type="application/json")
            self.assertEqual(response.status_code, 400)
        a.refresh_from_db()
        self.assertEqual(a.name, "First")
        self.assertEqual(a.phone, "+998901111111")

    def test_customer_deletion_preserves_orders_and_can_restore(self):
        self.create()
        c = Customer.objects.get()
        self.assertEqual(self.client.delete(f"/api/customers/{c.pk}/").status_code, 200)
        c.refresh_from_db()
        self.assertTrue(c.is_archived)
        data = self.client.get("/api/data/").json()
        self.assertEqual(data["customers"], [])
        self.assertEqual(len(data["orders"]), 1)
        self.assertEqual(self.client.delete(f"/api/customers/{c.pk}/").status_code, 404)
        # Adding the same phone restores the original customer and their history.
        response = self.client.post("/api/customers/", json.dumps({"name": "Restored", "phone": c.phone}), content_type="application/json")
        self.assertEqual(response.status_code, 201)
        self.assertEqual(response.json()["customer"]["id"], c.pk)
        self.assertEqual(Customer.objects.count(), 1)
        self.assertFalse(Customer.objects.get().is_archived)

    def test_customer_mutations_require_access_and_csrf(self):
        c = Customer.objects.create(name="Protected", phone="+998901111111")
        client = Client(enforce_csrf_checks=True)
        url = f"/api/customers/{c.pk}/"
        for method in ["put", "delete"]:
            self.assertEqual(getattr(client, method)(url).status_code, 403)
            with override_settings(REQUIRE_LOGIN=True):
                self.assertEqual(getattr(self.client, method)(url).status_code, 401)
        self.assertEqual(self.client.get(url).status_code, 405)

    def test_quick_status_changes_preserve_customer_payment_and_order_fields(self):
        order_id = self.create(paid=True).json()["order"]["id"]
        original = Order.objects.get(pk=order_id)
        for status in Order.Status.values:
            response = self.client.patch(f"/api/orders/{order_id}/status/", json.dumps({"status": status, "price": 1, "name": "Ignored"}), content_type="application/json")
            self.assertEqual(response.status_code, 200)
            self.assertEqual(response.json()["order"]["status"], status)
            order = Order.objects.get(pk=order_id)
            self.assertEqual(order.price, original.price)
            self.assertEqual(order.customer.name, original.customer.name)
            self.assertEqual(order.note, original.note)
            self.assertEqual(order.deadline, original.deadline)
            self.assertEqual(order.paid_at, original.paid_at)
            self.assertTrue(order.paid)

    def test_quick_status_invalid_requests_and_missing_order(self):
        order_id = self.create().json()["order"]["id"]
        url = f"/api/orders/{order_id}/status/"
        for body in [{}, {"status": "bad"}, [], {"status": ""}]:
            self.assertEqual(self.client.patch(url, json.dumps(body), content_type="application/json").status_code, 400)
        self.assertEqual(self.client.patch(url, "{", content_type="application/json").status_code, 400)
        self.assertEqual(Order.objects.get(pk=order_id).status, "received")
        self.assertEqual(self.client.get(url).status_code, 405)
        self.assertEqual(self.client.patch("/api/orders/999999/status/", json.dumps({"status": "completed"}), content_type="application/json").status_code, 404)

    def test_quick_status_requires_csrf_and_staff_access(self):
        order_id = self.create().json()["order"]["id"]
        url = f"/api/orders/{order_id}/status/"
        body = json.dumps({"status": "completed"})
        self.assertEqual(Client(enforce_csrf_checks=True).patch(url, body, content_type="application/json").status_code, 403)
        with override_settings(REQUIRE_LOGIN=True):
            self.assertEqual(self.client.patch(url, body, content_type="application/json").status_code, 401)

    def test_custom_service_name_and_all_twenty_icons(self):
        from .service_icons import SERVICE_ICONS
        self.assertEqual(len(SERVICE_ICONS), 20)
        for icon, label in SERVICE_ICONS:
            body = {**self.payload, "service_name": "  Maxsus   xizmat ", "service_icon": icon}
            body.pop("service")
            response = self.client.post("/api/orders/", json.dumps(body), content_type="application/json")
            self.assertEqual(response.status_code, 201)
            self.assertEqual(response.json()["order"]["service"], "Maxsus xizmat")
            self.assertEqual(response.json()["order"]["icon"], icon)

    def test_custom_service_edit_does_not_change_another_order(self):
        first = self.create(service_name="Maxsus xizmat", service_icon="printer").json()["order"]
        second = self.create(service_name="Maxsus xizmat", service_icon="camera").json()["order"]
        body = {**self.payload, "service_name": "Yangi nom", "service_icon": "shield"}
        self.assertEqual(self.client.put(f"/api/orders/{first['id']}/", json.dumps(body), content_type="application/json").status_code, 200)
        data = {o["id"]: o for o in self.client.get("/api/data/").json()["orders"]}
        self.assertEqual(data[first["id"]]["service"], "Yangi nom")
        self.assertEqual(data[first["id"]]["icon"], "shield")
        self.assertEqual(data[second["id"]]["service"], "Maxsus xizmat")
        self.assertEqual(data[second["id"]]["icon"], "camera")

    def test_custom_service_rejects_missing_name_and_invalid_icon(self):
        for name, icon in [("", "printer"), ("  ", "monitor"), ("Xizmat", "bad-icon"), ("Xizmat", ""), ("x"*121, "printer")]:
            body = {**self.payload, "service_name": name, "service_icon": icon}
            body.pop("service")
            self.assertEqual(self.client.post("/api/orders/", json.dumps(body), content_type="application/json").status_code, 400)
        self.assertFalse(Order.objects.exists())
        self.assertFalse(Customer.objects.exists())

    def test_initial_partial_payment_and_increment_to_full(self):
        import uuid
        order = self.create(amount_paid=30000).json()["order"]
        self.assertEqual(order["amount_paid"], 30000)
        self.assertEqual(order["balance"], 90000)
        self.assertFalse(order["paid"])
        url = f"/api/orders/{order['id']}/payments/"
        token = str(uuid.uuid4())
        body = json.dumps({"amount": 50000, "request_id": token})
        self.assertEqual(self.client.post(url, body, content_type="application/json").status_code, 201)
        # A retry cannot charge the same payment twice.
        self.assertEqual(self.client.post(url, body, content_type="application/json").status_code, 200)
        self.assertEqual(Order.objects.get(pk=order["id"]).amount_paid, 80000)
        self.assertEqual(Payment.objects.filter(order_id=order["id"]).count(), 2)
        response = self.client.post(url, json.dumps({"amount": 40000, "request_id": str(uuid.uuid4())}), content_type="application/json")
        self.assertTrue(response.json()["order"]["paid"])
        self.assertEqual(response.json()["order"]["balance"], 0)
        self.assertEqual(self.client.get("/api/data/").json()["today_revenue"], 120000)

    def test_invalid_partial_payments_do_not_change_totals(self):
        import uuid
        self.assertEqual(self.create(amount_paid=120001).status_code, 400)
        order = self.create(amount_paid=30000).json()["order"]
        url = f"/api/orders/{order['id']}/payments/"
        for value in [0, -1, 90001, "bad", 1.5]:
            response = self.client.post(url, json.dumps({"amount": value, "request_id": str(uuid.uuid4())}), content_type="application/json")
            self.assertEqual(response.status_code, 400)
        self.assertEqual(self.client.post(url, "[]", content_type="application/json").status_code, 400)
        self.assertEqual(Order.objects.get(pk=order["id"]).amount_paid, 30000)
        self.assertEqual(Payment.objects.count(), 1)

    def test_partial_payment_survives_order_edit_and_blocks_price_below_payment(self):
        order = self.create(amount_paid=30000).json()["order"]
        body = {**self.payload, "note": "Edited"}
        body.pop("paid")
        response = self.client.put(f"/api/orders/{order['id']}/", json.dumps(body), content_type="application/json")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()["order"]["amount_paid"], 30000)
        body["price"] = 29999
        self.assertEqual(self.client.put(f"/api/orders/{order['id']}/", json.dumps(body), content_type="application/json").status_code, 400)
        self.assertEqual(Order.objects.get(pk=order["id"]).price, 120000)

    def test_daily_revenue_counts_only_actual_payment_day(self):
        import uuid
        from datetime import timedelta
        from django.utils import timezone
        order = self.create(amount_paid=30000).json()["order"]
        Payment.objects.update(created_at=timezone.now()-timedelta(days=2))
        self.client.post(f"/api/orders/{order['id']}/payments/", json.dumps({"amount": 20000, "request_id": str(uuid.uuid4())}), content_type="application/json")
        self.assertEqual(self.client.get("/api/data/").json()["today_revenue"], 20000)

    def test_payment_endpoint_requires_access_and_csrf(self):
        import uuid
        order = self.create().json()["order"]
        url = f"/api/orders/{order['id']}/payments/"
        body = json.dumps({"amount": 10000, "request_id": str(uuid.uuid4())})
        self.assertEqual(Client(enforce_csrf_checks=True).post(url, body, content_type="application/json").status_code, 403)
        with override_settings(REQUIRE_LOGIN=True):
            self.assertEqual(self.client.post(url, body, content_type="application/json").status_code, 401)
        self.assertEqual(self.client.get(url).status_code, 200)

    def test_payment_history_has_dates_running_total_and_order_isolation(self):
        import uuid
        from datetime import timedelta
        from django.utils import timezone
        order = self.create(amount_paid=30000).json()["order"]
        first = Payment.objects.get(order_id=order["id"])
        first.created_at = timezone.now()-timedelta(days=2)
        first.save(update_fields=["created_at"])
        other = self.create(phone="+998901111111", amount_paid=5000).json()["order"]
        url = f"/api/orders/{order['id']}/payments/"
        self.client.post(url, json.dumps({"amount": 20000, "request_id": str(uuid.uuid4())}), content_type="application/json")
        result = self.client.get(url).json()
        self.assertEqual(result["order"]["id"], order["id"])
        self.assertEqual([p["amount"] for p in result["payments"]], [30000, 20000])
        self.assertEqual([p["running_total"] for p in result["payments"]], [30000, 50000])
        self.assertEqual(result["payments"][0]["created_at"], timezone.localtime(first.created_at).isoformat())
        self.assertTrue(all(p["created_at"].endswith("+05:00") for p in result["payments"]))
        self.assertEqual(len(self.client.get(f"/api/orders/{other['id']}/payments/").json()["payments"]), 1)
        # Updating order details must retain the original payment record and date.
        body = {**self.payload, "note": "Updated detail"}
        body.pop("paid")
        self.client.put(f"/api/orders/{order['id']}/", json.dumps(body), content_type="application/json")
        self.assertEqual(self.client.get(url).json()["payments"], result["payments"])

    def test_payment_history_empty_missing_and_access(self):
        order = self.create().json()["order"]
        url = f"/api/orders/{order['id']}/payments/"
        self.assertEqual(self.client.get(url).json()["payments"], [])
        self.assertEqual(self.client.get("/api/orders/999999/payments/").status_code, 404)
        self.assertEqual(self.client.put(url, "{}", content_type="application/json").status_code, 405)
        with override_settings(REQUIRE_LOGIN=True):
            self.assertEqual(self.client.get(url).status_code, 401)

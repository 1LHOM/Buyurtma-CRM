from datetime import datetime, timedelta, time
from django.core.management.base import BaseCommand
from django.db import transaction
from django.utils import timezone
from orders.models import Customer, Order, Service, Payment

class Command(BaseCommand):
    help = "Xizmatlar va namunaviy buyurtmalarni qo‘shish (mavjud buyurtmalar saqlanadi)."

    @transaction.atomic
    def handle(self, *args, **options):
        specs = [("Windows o‘rnatish", 120000, "monitor"), ("Hujjat chop etish", 35000, "file"),
                 ("Rezyume tayyorlash", 50000, "document"), ("Noutbukni tozalash", 150000, "wrench"),
                 ("Dizayn xizmati", 80000, "palette"), ("Dastur o‘rnatish", 60000, "layers")]
        services = [Service.objects.get_or_create(name=n, defaults={"price": p, "icon": i})[0] for n, p, i in specs]
        if Order.objects.exists():
            self.stdout.write("Xizmatlar tayyor. Mavjud buyurtmalar o‘zgartirilmadi.")
            return
        today = timezone.localdate()
        rows = [("Azamat", 0, 0, 16, "progress", True, 120000),
                ("Mubina", 1, 0, 17, "received", False, 35000),
                ("Ikromjon", 2, 1, 10, "scheduled", False, 50000),
                ("Zarina", 3, 4, 14, "scheduled", False, 150000),
                ("Sardor", 4, 0, 18, "progress", False, 80000),
                ("Madina", 1, 2, 11, "scheduled", False, 45000),
                ("Javohir", 5, 3, 15, "scheduled", False, 60000),
                ("Dilnoza", 2, 5, 12, "scheduled", False, 50000),
                ("Behruz", 3, 0, 9, "completed", True, 150000),
                ("Shahnoza", 4, 0, 10, "completed", True, 80000),
                ("Kamron", 1, 0, 11, "completed", True, 35000),
                ("Malika", 1, 0, 12, "completed", True, 40000),
                ("Alisher", 5, 0, 19, "progress", False, 60000)]
        for i, (name, service, offset, hour, status, paid, price) in enumerate(rows):
            customer = Customer.objects.create(name=name, phone=f"+99890{1234567 + i}")
            deadline = timezone.make_aware(datetime.combine(today + timedelta(days=offset), time(hour)))
            order = Order.objects.create(customer=customer, service=services[service], price=price, deadline=deadline,
                                 status=status, paid=paid, amount_paid=price if paid else 0, paid_at=timezone.now() if paid else None)
            if paid:
                Payment.objects.create(order=order, amount=price)
        self.stdout.write(self.style.SUCCESS("13 ta namunaviy buyurtma qo‘shildi."))

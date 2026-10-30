from django.db import models
from django.core.validators import MinValueValidator, RegexValidator
from django.utils import timezone

phone_validator = RegexValidator(r"^\+998\d{9}$", "Telefonni +998901234567 ko‘rinishida kiriting.")

class Customer(models.Model):
    name = models.CharField("Mijoz", max_length=120)
    phone = models.CharField("Telefon", max_length=13, unique=True, validators=[phone_validator])
    is_archived = models.BooleanField("Arxivlangan", default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["name"]
        verbose_name = "Mijoz"
        verbose_name_plural = "Mijozlar"

    def __str__(self):
        return self.name

class Service(models.Model):
    name = models.CharField("Xizmat", max_length=120)
    price = models.PositiveIntegerField("Narxi", default=0)
    icon = models.CharField(max_length=20, default="file")

    def __str__(self):
        return self.name

class Order(models.Model):
    class Status(models.TextChoices):
        RECEIVED = "received", "Qabul qilindi"
        PROGRESS = "progress", "Jarayonda"
        SCHEDULED = "scheduled", "Rejalashtirilgan"
        COMPLETED = "completed", "Yakunlangan"

    customer = models.ForeignKey(Customer, on_delete=models.PROTECT, related_name="orders", verbose_name="Mijoz")
    service = models.ForeignKey(Service, on_delete=models.PROTECT, verbose_name="Xizmat")
    service_name = models.CharField("Xizmat nomi", max_length=120, blank=True, default="")
    service_icon = models.CharField("Xizmat ikonkasi", max_length=20, blank=True, default="")
    price = models.PositiveIntegerField("Narxi", validators=[MinValueValidator(0)])
    deadline = models.DateTimeField("Tugatish sanasi", db_index=True)
    status = models.CharField("Holati", max_length=15, choices=Status.choices, default=Status.RECEIVED, db_index=True)
    paid = models.BooleanField("To‘langan", default=False)
    amount_paid = models.PositiveIntegerField("To‘langan summa", default=0)
    paid_at = models.DateTimeField(null=True, blank=True)
    note = models.TextField("Izoh", blank=True, max_length=2000)
    created_at = models.DateTimeField(default=timezone.now)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["deadline", "id"]
        verbose_name = "Buyurtma"
        verbose_name_plural = "Buyurtmalar"
        constraints = [models.CheckConstraint(condition=models.Q(price__gte=0), name="nonnegative_order_price"),
                       models.CheckConstraint(condition=models.Q(amount_paid__gte=0, amount_paid__lte=models.F("price")), name="valid_order_amount_paid")]

    @property
    def number(self):
        return self.pk + 1047

    def __str__(self):
        return f"#{self.number} — {self.customer}"

class Payment(models.Model):
    order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name="payments")
    amount = models.IntegerField("Summa")
    created_at = models.DateTimeField(default=timezone.now)
    request_id = models.UUIDField(null=True, blank=True, unique=True)

    class Meta:
        ordering = ["created_at", "id"]

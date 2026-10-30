import csv
import json
from functools import wraps
from django.conf import settings
from django.contrib.auth.views import redirect_to_login
from django.db import transaction
from django.db import IntegrityError
from django.db.models import Sum
from django.http import HttpResponse, JsonResponse
from django.shortcuts import get_object_or_404, render
from django.utils import timezone
from django.views.decorators.csrf import ensure_csrf_cookie
from django.views.decorators.cache import never_cache
from django.views.decorators.http import require_GET, require_http_methods, require_POST
from .forms import CustomerForm, OrderForm, OrderStatusForm, PaymentForm
from .models import Customer, Order, Service, Payment
from .service_icons import SERVICE_ICONS

def staff_access(view):
    @wraps(view)
    @never_cache
    def wrapped(request, *args, **kwargs):
        if settings.REQUIRE_LOGIN and not (request.user.is_authenticated and request.user.is_staff):
            if request.path.startswith("/api/"):
                return JsonResponse({"error": "Hisobingizga kiring.", "login_url": settings.LOGIN_URL}, status=401)
            if request.user.is_authenticated:
                return HttpResponse("Ushbu panelga faqat xodimlar kira oladi.", status=403)
            return redirect_to_login(request.get_full_path())
        return view(request, *args, **kwargs)
    return wrapped

def serialize_order(order):
    return {
        "id": order.id, "number": order.number, "customer_id": order.customer_id,
        "name": order.customer.name, "phone": order.customer.phone, "service_id": order.service_id,
        "service": order.service_name or order.service.name,
        "icon": order.service_icon or order.service.icon, "price": order.price,
        "deadline": timezone.localtime(order.deadline).strftime("%Y-%m-%dT%H:%M"),
        "status": order.status, "status_label": order.get_status_display(), "paid": order.paid,
        "amount_paid": order.amount_paid, "balance": order.price - order.amount_paid,
        "paid_at": timezone.localtime(order.paid_at).isoformat() if order.paid_at else None,
        "note": order.note, "created_at": timezone.localtime(order.created_at).isoformat(),
    }

@staff_access
@ensure_csrf_cookie
@require_GET
def index(request):
    return render(request, "index.html")

@staff_access
@require_GET
def data(request):
    orders = Order.objects.select_related("customer", "service")
    return JsonResponse({
        "orders": [serialize_order(o) for o in orders],
        "services": list(Service.objects.values("id", "name", "price", "icon")),
        "service_icons": [{"value": value, "label": label} for value, label in SERVICE_ICONS],
        "today_revenue": Payment.objects.filter(created_at__date=timezone.localdate()).aggregate(total=Sum("amount"))["total"] or 0,
        "customers": list(Customer.objects.filter(is_archived=False).values("id", "name", "phone")),
        "today": timezone.localdate().isoformat(),
        "user": request.user.get_full_name() or request.user.get_username() if request.user.is_authenticated else "Administrator",
        "authenticated": request.user.is_authenticated,
    })

def parse_body(request):
    try:
        body = json.loads(request.body)
        if not isinstance(body, dict):
            raise ValueError
        # Keep boolean values unambiguous rather than accepting a string such as "false".
        if "paid" in body and not isinstance(body["paid"], bool):
            raise ValueError
        return body
    except (ValueError, UnicodeDecodeError):
        return None

@transaction.atomic
def save_order(form, instance=None):
    fields = form.cleaned_data.copy()
    entered_amount = fields.pop("amount_paid", None)
    full_payment = fields.pop("paid", False)
    old_amount = instance.amount_paid if instance else 0
    new_amount = entered_amount if entered_amount is not None else (
        fields["price"] if full_payment else 0
    ) if "paid" in form.data else old_amount
    name, phone = fields.pop("name"), fields.pop("phone")
    service = fields.pop("service", None)
    service_name = fields.pop("service_name", "")
    service_icon = fields.pop("service_icon", "")
    if service_name:
        service = Service.objects.filter(name=service_name).order_by("pk").first() or Service.objects.create(
            name=service_name, icon=service_icon, price=fields["price"]
        )
    else:
        service_name, service_icon = service.name, service.icon
    customer, _ = Customer.objects.get_or_create(phone=phone, defaults={"name": name})
    if customer.name != name:
        customer.name = name
        customer.save(update_fields=["name"])
    if customer.is_archived:
        customer.is_archived = False
        customer.save(update_fields=["is_archived"])
    order = instance or Order()
    order.customer = customer
    order.service = service
    order.service_name = service_name
    order.service_icon = service_icon
    for key, value in fields.items():
        setattr(order, key, value)
    order.amount_paid = new_amount
    order.paid = new_amount >= order.price
    order.paid_at = (order.paid_at or timezone.now()) if new_amount else None
    order.save()
    if new_amount != old_amount:
        Payment.objects.create(order=order, amount=new_amount-old_amount)
    return order

@staff_access
@require_POST
def create_customer(request):
    body = parse_body(request)
    if body is None:
        return JsonResponse({"error": "Noto‘g‘ri JSON ma’lumot."}, status=400)
    form = CustomerForm(body)
    if not form.is_valid():
        return JsonResponse({"errors": form.errors}, status=400)
    customer, created = Customer.objects.get_or_create(
        phone=form.cleaned_data["phone"], defaults={"name": form.cleaned_data["name"]}
    )
    if not created and customer.is_archived:
        customer.name = form.cleaned_data["name"]
        customer.is_archived = False
        customer.save(update_fields=["name", "is_archived"])
    elif not created:
        return JsonResponse({"errors": {"phone": ["Ushbu telefon raqami bilan mijoz allaqachon mavjud."]}}, status=400)
    return JsonResponse({"customer": {"id": customer.id, "name": customer.name, "phone": customer.phone}}, status=201)

@staff_access
@require_http_methods(["PUT", "DELETE"])
def customer_detail(request, pk):
    customer = get_object_or_404(Customer, pk=pk, is_archived=False)
    if request.method == "DELETE":
        customer.is_archived = True
        customer.save(update_fields=["is_archived"])
        return JsonResponse({"ok": True})
    body = parse_body(request)
    if body is None:
        return JsonResponse({"error": "Noto‘g‘ri JSON ma’lumot."}, status=400)
    form = CustomerForm(body)
    if not form.is_valid():
        return JsonResponse({"errors": form.errors}, status=400)
    try:
        with transaction.atomic():
            customer.name = form.cleaned_data["name"]
            customer.phone = form.cleaned_data["phone"]
            customer.save(update_fields=["name", "phone"])
    except IntegrityError:
        return JsonResponse({"errors": {"phone": ["Ushbu telefon raqami boshqa mijozga tegishli."]}}, status=400)
    return JsonResponse({"customer": {"id": customer.id, "name": customer.name, "phone": customer.phone}})

@staff_access
@require_POST
def create_order(request):
    body = parse_body(request)
    if body is None:
        return JsonResponse({"error": "Noto‘g‘ri JSON ma’lumot."}, status=400)
    form = OrderForm(body)
    if not form.is_valid():
        return JsonResponse({"errors": form.errors}, status=400)
    order = save_order(form)
    return JsonResponse({"order": serialize_order(order)}, status=201)

@staff_access
@require_http_methods(["PUT", "DELETE"])
def order_detail(request, pk):
    with transaction.atomic():
        order = get_object_or_404(Order.objects.select_for_update().select_related("customer", "service"), pk=pk)
        if request.method == "DELETE":
            order.delete()
            return JsonResponse({"ok": True})
        body = parse_body(request)
        if body is None:
            return JsonResponse({"error": "Noto‘g‘ri JSON ma’lumot."}, status=400)
        form = OrderForm(body)
        if not form.is_valid():
            return JsonResponse({"errors": form.errors}, status=400)
        if "paid" not in body and form.cleaned_data.get("amount_paid") is None and form.cleaned_data["price"] < order.amount_paid:
            return JsonResponse({"errors": {"price": ["Narx avval to‘langan summadan kam bo‘lishi mumkin emas."]}}, status=400)
        return JsonResponse({"order": serialize_order(save_order(form, order))})

@staff_access
@require_http_methods(["GET", "POST"])
def add_payment(request, pk):
    if request.method == "GET":
        with transaction.atomic():
            order = get_object_or_404(Order.objects.select_for_update(of=("self",)).select_related("customer", "service"), pk=pk)
            history = []
            running_total = 0
            for payment in order.payments.order_by("created_at", "id"):
                running_total += payment.amount
                history.append({"id": payment.id, "amount": payment.amount,
                                "created_at": timezone.localtime(payment.created_at).isoformat(),
                                "running_total": running_total})
            return JsonResponse({"order": serialize_order(order), "payments": history})
    body = parse_body(request)
    form = PaymentForm(body or {})
    if body is None or not form.is_valid():
        return JsonResponse({"errors": form.errors or {"amount": ["Noto‘g‘ri to‘lov ma’lumoti."]}}, status=400)
    with transaction.atomic():
        order = get_object_or_404(Order.objects.select_for_update().select_related("customer", "service"), pk=pk)
        existing = Payment.objects.filter(request_id=form.cleaned_data["request_id"]).first()
        if existing:
            if existing.order_id != pk or existing.amount != form.cleaned_data["amount"]:
                return JsonResponse({"error": "Ushbu to‘lov so‘rovi allaqachon ishlatilgan."}, status=409)
            return JsonResponse({"order": serialize_order(order)})
        amount = form.cleaned_data["amount"]
        if amount > order.price - order.amount_paid:
            return JsonResponse({"errors": {"amount": ["Summa qolgan qarzdan oshmasligi kerak."]}}, status=400)
        try:
            with transaction.atomic():
                Payment.objects.create(order=order, amount=amount, request_id=form.cleaned_data["request_id"])
        except IntegrityError:
            # Another order can race using the same globally unique request ID.
            return JsonResponse({"error": "Ushbu to‘lov so‘rovi allaqachon ishlatilgan."}, status=409)
        order.amount_paid += amount
        order.paid = order.amount_paid == order.price
        order.paid_at = timezone.now()
        order.save(update_fields=["amount_paid", "paid", "paid_at", "updated_at"])
        return JsonResponse({"order": serialize_order(order)}, status=201)

@staff_access
@require_http_methods(["PATCH"])
def order_status(request, pk):
    body = parse_body(request)
    if body is None:
        return JsonResponse({"error": "Noto‘g‘ri JSON ma’lumot."}, status=400)
    form = OrderStatusForm(body)
    if not form.is_valid():
        return JsonResponse({"errors": form.errors}, status=400)
    with transaction.atomic():
        order = get_object_or_404(Order.objects.select_for_update().select_related("customer", "service"), pk=pk)
        order.status = form.cleaned_data["status"]
        order.save(update_fields=["status", "updated_at"])
        return JsonResponse({"order": serialize_order(order)})

@staff_access
@require_GET
def export_csv(request):
    response = HttpResponse(content_type="text/csv; charset=utf-8")
    response["Content-Disposition"] = 'attachment; filename="buyurtmalar.csv"'
    response.write("\ufeff")
    writer = csv.writer(response)
    writer.writerow(["Buyurtma", "Mijoz", "Telefon", "Xizmat", "Narxi", "Muddat", "Holati", "To‘lov", "To‘langan summa", "Qolgan qarz", "Izoh"])
    def safe(value):
        value = str(value)
        return "'" + value if value.lstrip().startswith(("=", "+", "-", "@")) else value
    for o in Order.objects.select_related("customer", "service"):
        writer.writerow([o.number, safe(o.customer.name), safe(o.customer.phone), safe(o.service_name or o.service.name), o.price,
                         timezone.localtime(o.deadline).strftime("%d.%m.%Y %H:%M"), o.get_status_display(),
                         "To‘langan" if o.paid else "Qisman to‘langan" if o.amount_paid else "Kutilmoqda", o.amount_paid, o.price-o.amount_paid, safe(o.note)])
    return response

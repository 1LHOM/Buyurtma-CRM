import re
from django import forms
from .models import Order, Service
from .service_icons import SERVICE_ICONS

class CustomerForm(forms.Form):
    name = forms.CharField(max_length=120, min_length=2)
    phone = forms.CharField(max_length=25)

    def clean_name(self):
        return " ".join(self.cleaned_data["name"].split())

    def clean_phone(self):
        phone = re.sub(r"[\s()\-]", "", self.cleaned_data["phone"])
        if not re.fullmatch(r"\+998\d{9}", phone):
            raise forms.ValidationError("Telefonni +998 90 123 45 67 ko‘rinishida kiriting.")
        return phone

class OrderForm(CustomerForm):
    service = forms.ModelChoiceField(queryset=Service.objects.all(), required=False)
    service_name = forms.CharField(max_length=120, required=False)
    service_icon = forms.ChoiceField(choices=SERVICE_ICONS, required=False)
    price = forms.IntegerField(min_value=0, max_value=999999999)
    deadline = forms.DateTimeField(input_formats=["%Y-%m-%dT%H:%M", "%Y-%m-%dT%H:%M:%S"])
    status = forms.ChoiceField(choices=Order.Status.choices)
    paid = forms.BooleanField(required=False)
    amount_paid = forms.IntegerField(min_value=0, max_value=999999999, required=False)
    note = forms.CharField(required=False, max_length=2000)

    def clean(self):
        data = super().clean()
        if data.get("amount_paid") is not None and data.get("price") is not None and data["amount_paid"] > data["price"]:
            self.add_error("amount_paid", "To‘lov buyurtma narxidan oshmasligi kerak.")
        name = " ".join(data.get("service_name", "").split())
        data["service_name"] = name
        if name:
            if not data.get("service_icon"):
                self.add_error("service_icon", "Xizmat uchun ikonka tanlang.")
        elif not data.get("service"):
            self.add_error("service_name", "Xizmat nomini kiriting.")
        return data

class OrderStatusForm(forms.Form):
    status = forms.ChoiceField(choices=Order.Status.choices)

class PaymentForm(forms.Form):
    amount = forms.IntegerField(min_value=1, max_value=999999999)
    request_id = forms.UUIDField()

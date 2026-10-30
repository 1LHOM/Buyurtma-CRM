from django.contrib import admin
from django import forms
from .models import Customer, Order, Service, Payment

class PaymentInline(admin.TabularInline):
    model = Payment
    fields = ["amount", "created_at"]
    readonly_fields = fields
    extra = 0
    can_delete = False

    def has_add_permission(self, request, obj=None):
        return False

class OrderAdminForm(forms.ModelForm):
    class Meta:
        model = Order
        fields = "__all__"

    def clean_price(self):
        price = self.cleaned_data["price"]
        if self.instance.pk and price < self.instance.amount_paid:
            raise forms.ValidationError("Narx avval to‘langan summadan kam bo‘lishi mumkin emas.")
        return price


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    form = OrderAdminForm
    list_display = ["number", "customer", "service", "price", "amount_paid", "deadline", "status", "paid"]
    readonly_fields = ["amount_paid", "paid", "paid_at"]
    inlines = [PaymentInline]
    list_filter = ["status", "paid", "service"]
    search_fields = ["customer__name", "customer__phone"]
    list_select_related = ["customer", "service"]

    def get_object(self, request, object_id, from_field=None):
        obj = super().get_object(request, object_id, from_field)
        # Django wraps admin POST changes in atomic(): lock before validation so
        # readonly payment values cannot overwrite a concurrent receipt.
        if request.method == "POST" and obj is not None:
            return Order.objects.select_for_update().get(pk=obj.pk)
        return obj

    def save_model(self, request, obj, form, change):
        obj.paid = obj.amount_paid >= obj.price
        super().save_model(request, obj, form, change)

@admin.register(Customer)
class CustomerAdmin(admin.ModelAdmin):
    list_display = ["name", "phone", "is_archived"]
    list_filter = ["is_archived"]
    search_fields = ["name", "phone"]

admin.site.register(Service)
admin.site.site_header = "Xizmat paneli"
admin.site.site_title = "Buyurtmalar"

from django.contrib import admin
from .models import Customer, Order, Service, Payment

class PaymentInline(admin.TabularInline):
    model = Payment
    fields = ["amount", "created_at"]
    readonly_fields = fields
    extra = 0
    can_delete = False

    def has_add_permission(self, request, obj=None):
        return False

@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ["number", "customer", "service", "price", "amount_paid", "deadline", "status", "paid"]
    readonly_fields = ["amount_paid", "paid", "paid_at"]
    inlines = [PaymentInline]
    list_filter = ["status", "paid", "service"]
    search_fields = ["customer__name", "customer__phone"]
    list_select_related = ["customer", "service"]

@admin.register(Customer)
class CustomerAdmin(admin.ModelAdmin):
    list_display = ["name", "phone", "is_archived"]
    list_filter = ["is_archived"]
    search_fields = ["name", "phone"]

admin.site.register(Service)
admin.site.site_header = "Xizmat paneli"
admin.site.site_title = "Buyurtmalar"

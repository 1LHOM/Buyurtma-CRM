from django.urls import path
from . import views

urlpatterns = [
    path("", views.index, name="index"),
    path("api/data/", views.data, name="data"),
    path("api/customers/", views.create_customer, name="create_customer"),
    path("api/customers/<int:pk>/", views.customer_detail, name="customer_detail"),
    path("api/orders/", views.create_order, name="create_order"),
    path("api/orders/<int:pk>/", views.order_detail, name="order_detail"),
    path("api/orders/<int:pk>/status/", views.order_status, name="order_status"),
    path("api/orders/<int:pk>/payments/", views.add_payment, name="add_payment"),
    path("hisobot.csv", views.export_csv, name="export_csv"),
]

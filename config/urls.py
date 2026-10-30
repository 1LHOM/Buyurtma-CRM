from django.contrib import admin
from django.contrib.auth import views as auth_views
from django.urls import include, path
from .health import health

urlpatterns = [
    path("healthz/", health, name="health"),
    path("admin/", admin.site.urls),
    path("kirish/", auth_views.LoginView.as_view(template_name="login.html", next_page="/"), name="login"),
    path("chiqish/", auth_views.LogoutView.as_view(next_page="/kirish/"), name="logout"),
    path("", include("orders.urls")),
]

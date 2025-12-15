# mfuko/urls.py
from django.contrib import admin
from django.urls import path, include
from django.contrib.auth import views as auth_views
from core.views import register
from . import settings
from django.conf.urls.static import static


urlpatterns = [
    path("admin/", admin.site.urls),
    path("", include("core.urls", namespace="core")),
    
        # Auth
    path(
        "accounts/login/",
        auth_views.LoginView.as_view(template_name="core/registration/login.html"),
        name="login"
    ),
    path("accounts/logout/", auth_views.LogoutView.as_view(), name="logout"),

    # Register
    path("accounts/register/", register, name="register"),

    # Password management (déjà présents)
    path("accounts/", include("django.contrib.auth.urls")),
    
]
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

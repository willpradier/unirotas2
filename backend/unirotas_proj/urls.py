
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", include("core.urls")),
    path("adminpanel/", include("adminpanel.urls")),
    path("clientpanel/", include("clientpanel.urls")),
    path("accounts/", include("accounts.urls")),

]

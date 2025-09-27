# backend/accounts/urls.py
from django.urls import path
from django.contrib.auth import views as auth_views
from .views import ProfileRedirectView

app_name = "accounts"

urlpatterns = [
    # redireciona usuário logado para o painel certo (admin / cliente / passageiro)
    path("after-login/", ProfileRedirectView.as_view(), name="after_login"),

    # login/logout
    path("login/",  auth_views.LoginView.as_view(
        template_name="accounts/login.html"  # ajuste se seu template for outro
    ), name="login"),
    path("logout/", auth_views.LogoutView.as_view(
        next_page="/"  # para onde ir depois do logout
    ), name="logout"),
]

from django.urls import path
from . import views

app_name = "clientpanel"

urlpatterns = [
    path("", views.dashboard, name="dashboard"),
    path("passageiros/", views.passageiros, name="passageiros"),
    path("solicitar-corrida/", views.solicitar_corrida, name="solicitar_corrida"),
    path("solicitacoes/", views.solicitacoes, name="solicitacoes"),
]

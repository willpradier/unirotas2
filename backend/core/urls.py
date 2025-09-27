# backend/core/urls.py
from django.urls import path
from django.views.generic import TemplateView

app_name = "core"
urlpatterns = [
    path("", TemplateView.as_view(template_name="core/index.html"), name="home"),
    path("sobre/", TemplateView.as_view(template_name="core/sobre.html"), name="sobre"),
    path("servicos/", TemplateView.as_view(template_name="core/servicos.html"), name="servicos"),
    path("contato/", TemplateView.as_view(template_name="core/contato.html"), name="contato"),
]

from django.urls import path
from . import views

app_name = "adminpanel"

urlpatterns = [
    path("", views.dashboard, name="dashboard"),

    # ------- Clientes (Empresas)
    path("clientes/",                         views.clientes_lista,   name="clientes_lista"),
    path("clientes/novo/",                    views.clientes_novo,    name="clientes_novo"),
    path("clientes/<int:pk>/editar/",         views.clientes_editar,  name="clientes_editar"),
    path("clientes/<int:pk>/remover/",        views.clientes_remover, name="clientes_remover"),
    path("clientes/<int:pk>/",                views.empresa_detalhe,  name="empresa_detalhe"),

    # ------- Gestores por empresa
    path("clientes/<int:pk>/gestores/",                       views.gestores_lista,   name="gestores_lista"),
    path("clientes/<int:pk>/gestores/add/",                   views.gestores_add,     name="gestores_add"),
    path("clientes/<int:pk>/gestores/<int:gestor_id>/remover/", views.gestores_remover, name="gestores_remover"),


    # Passageiros por empresa
    path("clientes/<int:pk>/passageiros/add/",                   views.passageiros_add,     name="passageiros_add"),
    path("clientes/<int:pk>/passageiros/<int:passenger_id>/remover/", views.passageiros_remover, name="passageiros_remover"),

    # ------- Demais menus
    path("transporte-extra/",  views.transporte_extra,  name="transporte_extra"),
    path("locais/",            views.locais,            name="locais"),
    path("motivos/",           views.motivos,           name="motivos"),
    path("motoristas/",        views.motoristas,        name="motoristas"),
    path("pontos-de-apanho/",  views.pontos_de_apanho,  name="pontos_de_apanho"),
    path("rotas/",             views.rotas,             name="rotas"),
    path("turnos/",            views.turnos,            name="turnos"),
    path("usuarios/",          views.usuarios,          name="usuarios"),
    path("veiculos/",          views.veiculos,          name="veiculos"),
]

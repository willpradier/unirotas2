# backend/adminpanel/views.py
from __future__ import annotations

import re

from django.contrib import messages
from django.contrib.auth.decorators import login_required, user_passes_test
from django.core.paginator import Paginator
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render

# MODELS
from operations.models import Company, ClientProfile, Passenger

# FORMS
from .forms import CompanyForm, GestorAddForm, PassengerForm


# ----------------------------------------------------------------------
# Helpers
# ----------------------------------------------------------------------
def _digits(s: str | None) -> str:
    """Mantém somente dígitos (útil para buscar CNPJ)."""
    return re.sub(r"\D+", "", s or "")


def is_admin(u) -> bool:
    # Se você usa outro(s) grupos, inclua aqui (ex.: "CLIENT_ADMIN")
    return u.is_superuser or u.groups.filter(name__in=["ADMIN", "UNI_SUPERADMIN"]).exists()


admin_required = user_passes_test(is_admin)


# ----------------------------------------------------------------------
# Stubs / páginas simples do painel
# ----------------------------------------------------------------------
@login_required
@admin_required
def dashboard(request):
    return render(request, "adminpanel/dashboard.html")


@login_required
@admin_required
def transporte_extra(request):
    return render(request, "adminpanel/transporte_extra.html")


@login_required
@admin_required
def locais(request):
    return render(request, "adminpanel/locais.html")


@login_required
@admin_required
def motivos(request):
    return render(request, "adminpanel/motivos.html")


@login_required
@admin_required
def motoristas(request):
    return render(request, "adminpanel/motoristas.html")


@login_required
@admin_required
def pontos_de_apanho(request):
    return render(request, "adminpanel/pontos_de_apanho.html")


@login_required
@admin_required
def rotas(request):
    return render(request, "adminpanel/rotas.html")


@login_required
@admin_required
def turnos(request):
    return render(request, "adminpanel/turnos.html")


@login_required
@admin_required
def usuarios(request):
    return render(request, "adminpanel/usuarios.html")


@login_required
@admin_required
def veiculos(request):
    return render(request, "adminpanel/veiculos.html")


# ----------------------------------------------------------------------
# CLIENTES (Empresas)
#   - Lista com busca/paginação
#   - Criar/Editar/Remover
#   - Detalhe
# ----------------------------------------------------------------------
@login_required
@admin_required
def clientes_lista(request):
    """Lista paginada com busca por razão social ou CNPJ (10 por página)."""
    q = (request.GET.get("q") or "").strip()
    empresas_qs = Company.objects.all().order_by("name")

    if q:
        qdigits = _digits(q)
        empresas_qs = empresas_qs.filter(
            Q(name__icontains=q) |
            Q(cnpj__icontains=qdigits)
        )

    paginator = Paginator(empresas_qs, 10)
    page_obj = paginator.get_page(request.GET.get("page"))

    # Telefone do gestor "master" (se existir), senão o primeiro gestor da empresa
    company_ids = [c.id for c in page_obj.object_list]
    perfis = list(
        ClientProfile.objects.filter(company_id__in=company_ids).select_related("user")
    )

    master_phone: dict[int, str] = {}  # company_id -> telefone

    # 1ª passada: tenta master explícito (is_master/role == MASTER)
    for p in perfis:
        is_master = bool(getattr(p, "is_master", False)) or getattr(p, "role", "") == "MASTER"
        if is_master and p.company_id not in master_phone:
            phone = getattr(p, "phone", "") or getattr(p, "telefone", "") or ""
            master_phone[p.company_id] = phone

    # 2ª passada: fallback para qualquer gestor
    for p in perfis:
        if p.company_id not in master_phone:
            phone = getattr(p, "phone", "") or getattr(p, "telefone", "") or ""
            master_phone[p.company_id] = phone

    context = {
        "page_obj": page_obj,
        "q": q,
        "master_phone": master_phone,
    }
    return render(request, "adminpanel/clientes_lista.html", context)


@login_required
@admin_required
def clientes_novo(request):
    if request.method == "POST":
        form = CompanyForm(request.POST, request.FILES)
        if form.is_valid():
            empresa = form.save()
            messages.success(request, "Empresa criada com sucesso.")
            return redirect("adminpanel:gestores_lista", pk=empresa.pk)
        messages.error(request, "Corrija os campos em destaque e tente novamente.")
    else:
        form = CompanyForm()

    return render(
        request,
        "adminpanel/clientes_form.html",
        {"form": form, "titulo": "Nova Empresa"},
    )


@login_required
@admin_required
def clientes_editar(request, pk: int):
    empresa = get_object_or_404(Company, pk=pk)

    if request.method == "POST":
        form = CompanyForm(request.POST, request.FILES, instance=empresa)
        if form.is_valid():
            empresa = form.save()
            messages.success(request, "Empresa atualizada com sucesso.")
            return redirect("adminpanel:empresa_detalhe", pk=empresa.pk)
        messages.error(request, "Corrija os campos em destaque e tente novamente.")
    else:
        form = CompanyForm(instance=empresa)

    return render(
        request,
        "adminpanel/clientes_form.html",
        {"form": form, "titulo": f"Editar: {empresa.name}"},
    )


@login_required
@admin_required
def clientes_remover(request, pk: int):
    empresa = get_object_or_404(Company, pk=pk)
    if request.method == "POST":
        nome = empresa.name
        empresa.delete()
        messages.success(request, f"Empresa '{nome}' removida.")
        return redirect("adminpanel:clientes_lista")
    return render(
        request,
        "adminpanel/confirm_delete.html",
        {"obj": empresa, "voltar": "adminpanel:clientes_lista"},
    )


@login_required
@admin_required
def empresa_detalhe(request, pk: int):
    empresa = get_object_or_404(Company, pk=pk)
    return render(request, "adminpanel/empresa_detalhe.html", {"empresa": empresa})


# ----------------------------------------------------------------------
# GESTORES + PASSAGEIROS por empresa
# ----------------------------------------------------------------------
@login_required
@admin_required
def gestores_lista(request, pk: int):
    empresa = get_object_or_404(Company, pk=pk)
    gestores = ClientProfile.objects.filter(company=empresa).select_related("user")
    passageiros = Passenger.objects.filter(company=empresa)

    form_gestor = GestorAddForm(company=empresa)
    form_passageiro = PassengerForm()

    ctx = {
        "empresa": empresa,
        "gestores": gestores,
        "passageiros": passageiros,
        "form": form_gestor,              
        "form_passageiro": form_passageiro,
    }
    return render(request, "adminpanel/gestores_lista.html", ctx)


@login_required
@admin_required
def gestores_add(request, pk: int):
    empresa = get_object_or_404(Company, pk=pk)
    if request.method == "POST":
        form = GestorAddForm(request.POST, company=empresa)
        if form.is_valid():
            form.save()
            messages.success(request, "Gestor adicionado à empresa.")
        else:
            messages.error(request, "Verifique os dados do gestor.")
    return redirect("adminpanel:gestores_lista", pk=empresa.pk)


@login_required
@admin_required
def gestores_remover(request, pk: int, gestor_id: int):
    empresa = get_object_or_404(Company, pk=pk)
    gp = get_object_or_404(ClientProfile, pk=gestor_id, company=empresa)
    if request.method == "POST":
        gp.delete()
        messages.success(request, "Gestor removido da empresa.")
        return redirect("adminpanel:gestores_lista", pk=empresa.pk)
    return render(
        request,
        "adminpanel/confirm_delete.html",
        {
            "obj": gp.user,
            "voltar": "adminpanel:gestores_lista",
            "voltar_kwargs": {"pk": empresa.pk},
        },
    )


@login_required
@admin_required
def passageiros_add(request, pk: int):
    empresa = get_object_or_404(Company, pk=pk)
    if request.method == "POST":
        form = PassengerForm(request.POST)
        if form.is_valid():
            p = form.save(commit=False)
            p.company = empresa
            p.save()
            messages.success(request, "Passageiro adicionado.")
        else:
            messages.error(request, "Verifique os dados do passageiro.")
    return redirect("adminpanel:gestores_lista", pk=empresa.pk)


@login_required
@admin_required
def passageiros_remover(request, pk: int, passenger_id: int):
    empresa = get_object_or_404(Company, pk=pk)
    passageiro = get_object_or_404(Passenger, pk=passenger_id, company=empresa)
    if request.method == "POST":
        passageiro.delete()
        messages.success(request, "Passageiro removido.")
        return redirect("adminpanel:gestores_lista", pk=empresa.pk)
    return render(
        request,
        "adminpanel/confirm_delete.html",
        {
            "obj": passageiro.full_name,
            "voltar": "adminpanel:gestores_lista",
            "voltar_kwargs": {"pk": empresa.pk},
        },
    )

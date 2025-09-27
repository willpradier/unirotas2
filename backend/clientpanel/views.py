from django.contrib.auth.decorators import login_required, user_passes_test
from django.shortcuts import render

CLIENT_GROUPS = ["CLIENTE", "CLIENT_USER"]

def is_client(u):
    return (not u.is_superuser) and u.groups.filter(name__in=CLIENT_GROUPS).exists()

client_required = user_passes_test(is_client)

@login_required
@client_required
def dashboard(request):
    return render(request, "painel_cliente/dashboard.html")

@login_required
@client_required
def passageiros(request):
    return render(request, "painel_cliente/passageiros.html")

@login_required
@client_required
def solicitar_corrida(request):
    return render(request, "painel_cliente/solicitar_corrida.html")

@login_required
@client_required
def solicitacoes(request):
    return render(request, "painel_cliente/solicitacoes.html")

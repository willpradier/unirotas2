from django.shortcuts import redirect
from django.views import View
from django.contrib.auth.mixins import LoginRequiredMixin

ADMIN_GROUPS  = ["ADMIN", "CLIENT_ADMIN", "UNI_SUPERADMIN"]
CLIENT_GROUPS = ["CLIENTE", "CLIENT_USER"]
PASS_GROUPS   = ["PASSAGEIRO", "CLIENT_PASSENGER"]

class ProfileRedirectView(LoginRequiredMixin, View):
    def get(self, request):
        u = request.user
        # PRIORIDADE: superuser/admin primeiro
        if u.is_superuser or u.groups.filter(name__in=ADMIN_GROUPS).exists():
            return redirect("adminpanel:dashboard")
        if u.groups.filter(name__in=CLIENT_GROUPS).exists():
            return redirect("clientpanel:dashboard")
        if u.groups.filter(name__in=PASS_GROUPS).exists():
            return redirect("passengerpanel:dashboard")
        # fallback seguro
        return redirect("logout")

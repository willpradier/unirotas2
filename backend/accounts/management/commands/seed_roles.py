from django.core.management.base import BaseCommand
from django.contrib.auth.models import Group

class Command(BaseCommand):
    help = "Cria grupos padrão do UniRotas"

    def handle(self, *args, **kwargs):
        roles = ["UNI_SUPERADMIN", "CLIENT_ADMIN", "CLIENT_USER"]
        for name in roles:
            Group.objects.get_or_create(name=name)
        self.stdout.write(self.style.SUCCESS("Grupos criados/ok."))

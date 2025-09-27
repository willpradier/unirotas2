# backend/operations/apps.py
from django.apps import AppConfig

class OperationsConfig(AppConfig):
    default_auto_field = "django.db.models.BigAutoField"
    name = "operations"

    def ready(self):
        # Por enquanto não carregamos signals para não travar migrações
        # (quando criarmos/ajustarmos os signals de verdade, reativamos)
        pass
        # ou, se preferir manter e não quebrar:
        # try:
        #     from . import signals  # noqa: F401
        # except Exception:
        #     pass

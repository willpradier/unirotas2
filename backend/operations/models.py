from django.db import models
from django.conf import settings
import re
from django.core.validators import RegexValidator, EmailValidator
 
 
#escolha dos estados brasileiros
UF_CHOICES = [
    ("AC","AC"),("AL","AL"),("AP","AP"),("AM","AM"),("BA","BA"),("CE","CE"),
    ("DF","DF"),("ES","ES"),("GO","GO"),("MA","MA"),("MT","MT"),("MS","MS"),
    ("MG","MG"),("PA","PA"),("PB","PB"),("PR","PR"),("PE","PE"),("PI","PI"),
    ("RJ","RJ"),("RN","RN"),("RS","RS"),("RO","RO"),("RR","RR"),("SC","SC"),
    ("SP","SP"),("SE","SE"),("TO","TO"),
]

only_digits = lambda v: re.sub(r"\D", "", v or "")

class Company(models.Model):
    name = models.CharField("Nome da empresa", max_length=150, unique=True)
    logo = models.ImageField("Logo", upload_to="logos/", blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    cnpj   = models.CharField(
        "CNPJ", max_length=14, unique=True, default="",
        validators=[RegexValidator(r"^\d{14}$", "CNPJ deve conter 14 dígitos.")]
    )
    ie     = models.CharField("Inscrição Estadual", max_length=30, blank=True, default="")
    email  = models.EmailField("E-mail", blank=True, default="")
    phone  = models.CharField("Telefone", max_length=20, blank=True, default="")

    street = models.CharField("Logradouro", max_length=120, default="")
    number = models.CharField("Número", max_length=10, default="")
    complement = models.CharField("Complemento", max_length=60, blank=True, default="")
    district = models.CharField("Bairro", max_length=60, default="")
    city   = models.CharField("Cidade", max_length=60, default="")
    uf     = models.CharField("UF", max_length=2, choices=UF_CHOICES, default="SP")
    cep    = models.CharField(
        "CEP", max_length=8, default="",
        validators=[RegexValidator(r"^\d{8}$", "CEP deve conter 8 dígitos.")]
    )

    active = models.BooleanField("Ativa", default=True)
    created_at = models.DateTimeField("Criada em", auto_now_add=True)
    updated_at = models.DateTimeField("Atualizada em", auto_now=True)

    def save(self, *args, **kwargs):
        # normalizações “de banco”
        self.cnpj = only_digits(self.cnpj)
        self.cep  = only_digits(self.cep)
        self.uf   = (self.uf or "").upper()
        self.email = (self.email or "").lower()
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name


    class Meta:
        verbose_name = "Empresa"
        verbose_name_plural = "Empresas"

    def __str__(self):
        return self.name

class ClientProfile(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="clientprofile")
    company = models.ForeignKey(Company, on_delete=models.CASCADE, related_name="users")

    class Meta:
        verbose_name = "Perfil de Cliente"
        verbose_name_plural = "Perfis de Clientes"

    def __str__(self):
        return f"{self.user.username} → {self.company.name}"
    
    # --- Passageiros por empresa ---
class Passenger(models.Model):
    company = models.ForeignKey(Company, on_delete=models.CASCADE, related_name="passengers")
    full_name = models.CharField("Nome completo", max_length=150)
    email = models.EmailField("E-mail", blank=True)
    phone = models.CharField("Telefone", max_length=30, blank=True)
    document = models.CharField("CPF", max_length=20, blank=False)  # opcional
    active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["full_name"]

    def __str__(self):
        return f"{self.full_name} ({self.company.name})"
    

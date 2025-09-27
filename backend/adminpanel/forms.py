from django import forms
from django.contrib.auth import get_user_model
from operations.models import Company, ClientProfile
from operations.models import Company, ClientProfile, Passenger
import re

User = get_user_model()

class CompanyForm(forms.ModelForm):
    class Meta:
        model = Company
        fields = ["name", "logo"]

class GestorAddForm(forms.Form):
    user = forms.ModelChoiceField(
        queryset=User.objects.none(),
        label="Usuário (gestor)",
        help_text="Selecione um usuário do grupo CLIENT_USER que ainda não tenha perfil de cliente.",
    )

    def __init__(self, *args, company=None, **kwargs):
        super().__init__(*args, **kwargs)
        qs = User.objects.filter(groups__name="CLIENT_USER").exclude(clientprofile__isnull=False).order_by("username")
        self.fields["user"].queryset = qs
        self.company = company

    def save(self):
        user = self.cleaned_data["user"]
        return ClientProfile.objects.create(user=user, company=self.company)
    

class PassengerForm(forms.ModelForm):
    class Meta:
        model = Passenger
        fields = ["full_name", "email", "phone", "document", "active"]
        labels = {
            "full_name": "Nome do passageiro",
            "email": "E-mail",
            "phone": "Telefone",
            "document": "CPF",
            "active": "Ativo",
        }
        widgets = {
            "full_name": forms.TextInput(attrs={"placeholder": "Ex.: João da Silva"}),
            "email": forms.EmailInput(attrs={"placeholder": "joao@empresa.com"}),
            "phone": forms.TextInput(attrs={"placeholder": "(11) 99999-0000"}),
            "document": forms.TextInput(attrs={"placeholder": "000.000.000-00"}),
        }

def _digits(val): return re.sub(r"\D", "", val or "")

def _cnpj_is_valid(cnpj: str) -> bool:
    c = _digits(cnpj)
    if len(c) != 14 or c in {c[0]*14 for c in ["0","1","2","3","4","5","6","7","8","9"]}:
        return False
    def dv(num):
        s = sum(int(a)*b for a,b in zip(num, list(range(len(num)-7,1,-1))+list(range(9,1,-1))))
        r = 11 - (s % 11)
        return "0" if r >= 10 else str(r)
    d1 = dv(c[:12])
    d2 = dv(c[:13])
    return c[-2:] == d1 + d2

class CompanyForm(forms.ModelForm):
    class Meta:
        model = Company
        fields = [
            "name","cnpj","ie","email","phone",
            "street","number","complement","district","city","uf","cep",
            "logo","active",
        ]
        labels = {
            "name":"Razão Social","ie":"Inscrição Estadual","cep":"CEP",
            "uf":"UF","street":"Logradouro","district":"Bairro",
        }

    # obrigatoriedade no form (mesmo que o model aceite default vazio)
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        required = ["name","cnpj","email","phone","street","number","district","city","uf","cep"]
        for f in required:
            self.fields[f].required = True

    def clean_cnpj(self):
        cnpj = _digits(self.cleaned_data["cnpj"])
        if not _cnpj_is_valid(cnpj):
            raise forms.ValidationError("CNPJ inválido.")
        return cnpj

    def clean_cep(self):
        cep = _digits(self.cleaned_data["cep"])
        if len(cep) != 8:
            raise forms.ValidationError("CEP deve conter 8 dígitos.")
        return cep

    def clean_email(self):
        return (self.cleaned_data.get("email") or "").lower()

    def clean_uf(self):
        return (self.cleaned_data.get("uf") or "").upper()
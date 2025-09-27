from django.contrib import admin
from .models import Company, ClientProfile

@admin.register(Company)
class CompanyAdmin(admin.ModelAdmin):
    list_display = ("name",)
    search_fields = ("name",)

@admin.register(ClientProfile)
class ClientProfileAdmin(admin.ModelAdmin):
    list_display = ("user", "company")
    search_fields = ("user__username", "company__name")

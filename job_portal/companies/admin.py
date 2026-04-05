from django.contrib import admin

from .models import Company, PreferredCompany


@admin.register(Company)
class CompanyAdmin(admin.ModelAdmin):
    list_display = ("name", "location", "package", "logo")
    search_fields = ("name", "location")


@admin.register(PreferredCompany)
class PreferredCompanyAdmin(admin.ModelAdmin):
    list_display = ("user", "company")

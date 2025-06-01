from django.contrib import admin
from src.apps.organization.models import Official, Organization


@admin.register(Organization)
class OrganizationAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "name_uz",
        "organization_type",
    )
    list_filter = (
        "region",
        "organization_type",
    )


@admin.register(Official)
class OfficialAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "first_name",
        "last_name",
        "middle_name",
        "passport_serial",
        "organization",
    )
    list_filter = ("organization__organization_type",)

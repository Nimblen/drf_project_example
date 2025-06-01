from django.contrib import admin
from src.apps.dictionary.models import District, Region


@admin.register(District)
class DistrictAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "name_uz",
        "name_ru",
        "region",
    )
    list_filter = ("region",)


@admin.register(Region)
class RegionAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "name_uz",
        "name_ru",
        "order_number",
    )

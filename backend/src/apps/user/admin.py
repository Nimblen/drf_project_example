from django.contrib import admin
from django.contrib.auth.admin import AdminPasswordChangeForm, UserAdmin
from src.apps.user.forms import UserChangeForm, UserCreationForm
from src.apps.user.models import Action, Role, User


@admin.register(Action)
class ActionAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "name",
        "is_active",
    )


@admin.register(Role)
class RoleAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "name_uz",
        "organization_type",
    )
    list_filter = ["organization_type"]


class CustomUserAdmin(UserAdmin):
    fieldsets = (
        (
            None,
            {
                "fields": (
                    "username",
                    "password",
                    "organization",
                    "role",
                )
            },
        ),
        (
            "Permissions",
            {
                "fields": (
                    "is_staff",
                    "is_active",
                    "is_superuser",
                    "user_permissions",
                    "groups",
                )
            },
        ),
        ("Important dates", {"fields": ("last_login", "created_at")}),
    )
    limited_fieldset = (
        (None, {"fields": ("username",)}),
        ("Important dates", {"fields": ("last_login", "created_at")}),
    )

    add_fieldsets = (
        (
            None,
            {
                "classes": ("wide",),
                "fields": (
                    "username",
                    "password1",
                    "password2",
                    "organization",
                ),
            },
        ),
    )

    form = UserChangeForm
    add_form = UserCreationForm
    change_password_form = AdminPasswordChangeForm

    list_display = (
        "id",
        "username",
        "organization",
        "role",
        "is_active",
    )
    list_filter = ("organization__organization_type", "is_active")
    search_fields = (
        "username",
        "organization__name_uz",
        "role__name_uz",
    )
    ordering = ("-id",)
    readonly_fields = ("last_login", "created_at")


admin.site.register(User, CustomUserAdmin)

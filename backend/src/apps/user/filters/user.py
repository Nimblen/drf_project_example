import django_filters
from django.db.models import Q
from src.apps.user.models import User


class UserFilter(django_filters.FilterSet):
    username = django_filters.CharFilter(lookup_expr="icontains")
    role = django_filters.NumberFilter(field_name="role_id", lookup_expr="exact")
    organization = django_filters.NumberFilter(
        field_name="organization_id", lookup_expr="exact"
    )

    class Meta:
        model = User
        fields = [
            "username",
            "role",
            "organization",
        ]

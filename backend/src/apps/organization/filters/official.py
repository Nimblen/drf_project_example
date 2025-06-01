import django_filters
from src.apps.organization.models import Official


class OfficialFilter(django_filters.FilterSet):
    organization = django_filters.NumberFilter(
        field_name="organization_id", lookup_expr="exact"
    )

    class Meta:
        model = Official
        fields = [
            "organization",
        ]

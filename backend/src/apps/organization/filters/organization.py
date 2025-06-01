import django_filters
from src.apps.core.constants import OrganizationTypes
from src.apps.organization.models import Organization


class OrganizationFilter(django_filters.FilterSet):
    region = django_filters.NumberFilter(field_name="region_id")
    district = django_filters.CharFilter(field_name="district_id")
    organization_type = django_filters.ChoiceFilter(
        choices=OrganizationTypes.ORGANIZATION_TYPE_CHOICES
    )
    parent = django_filters.NumberFilter(field_name="parent_id")

    class Meta:
        model = Organization
        fields = [
            "region",
            "district",
            "organization_type",
            "parent",
        ]

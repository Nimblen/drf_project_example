from django.db.models import Q
from src.apps.core.constants import OrganizationTypes


def get_official_filter_args(request):
    filter_args_list = {
        OrganizationTypes.CENTRAL_HEADQUARTERS: Q(
            organization__organization_type__in=[
                OrganizationTypes.CENTRAL_HEADQUARTERS,
                OrganizationTypes.REGIONAL_HEADQUARTERS,
                OrganizationTypes.DISTRICT_HEADQUARTERS,
            ]
        ),
        OrganizationTypes.REGIONAL_HEADQUARTERS: Q(
            organization__organization_type__in=[
                OrganizationTypes.REGIONAL_HEADQUARTERS,
                OrganizationTypes.DISTRICT_HEADQUARTERS,
            ],
            organization__region_id=request.user.organization.region_id,
        ),
        OrganizationTypes.DISTRICT_HEADQUARTERS: Q(
            organization_id=request.user.organization_id,
        ),
    }

    filter_args = filter_args_list.get(request.user.organization.organization_type)

    return filter_args

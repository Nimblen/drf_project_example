from django.core.management.base import BaseCommand
from django.db.models import Q
from src.apps.core.constants import OrganizationRoleNames, OrganizationTypes
from src.apps.user.models import Action, Role

ORGANIZATION_ROLE_ACTIONS = {
    OrganizationTypes.CENTRAL_HEADQUARTERS: OrganizationRoleNames.CHQ_ROLE_NAME,
    OrganizationTypes.REGIONAL_HEADQUARTERS: OrganizationRoleNames.RHQ_ROLE_NAME,
    OrganizationTypes.DISTRICT_HEADQUARTERS: OrganizationRoleNames.DHQ_ROLE_NAME,
}


def get_actions_for_role_organization_type(organization_type):
    filter_args = Q(
        organization_types__contains=[organization_type],
    )
    actions = Action.objects.filter(filter_args)
    return actions


class Command(BaseCommand):
    help = "Create or update roles for organization types"

    def handle(self, *args, **kwargs):
        for organization_type, role_name in ORGANIZATION_ROLE_ACTIONS.items():
            actions = get_actions_for_role_organization_type(organization_type)

            role, _ = Role.objects.get_or_create(
                organization_type=organization_type,
                name_uz=role_name,
            )
            role.actions.set(actions)

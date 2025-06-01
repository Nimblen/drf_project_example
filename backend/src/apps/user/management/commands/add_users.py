from django.core.management.base import BaseCommand
from src.apps.core.constants import (
    OrganizationRoleNames,
    OrganizationTypes,
)
from src.apps.dictionary.models import District, Region
from src.apps.organization.models import Organization
from src.apps.user.models import Role, User


class Command(BaseCommand):
    help = "Create users for organizations"
    USER_PASSWORD = "qweasdzxc"

    def handle(self, *args, **kwargs):
        self.create_chq_users()
        self.create_rhq_users()
        self.create_dhq_users()

    def create_chq_users(self):
        organization = Organization.objects.get(
            organization_type=OrganizationTypes.CENTRAL_HEADQUARTERS,
        )

        # member creation
        role = Role.objects.get(
            organization_type=OrganizationTypes.CENTRAL_HEADQUARTERS,
            name_uz=OrganizationRoleNames.CHQ_ROLE_NAME,
        )
        username = "msk_shtab"
        user, _ = User.objects.update_or_create(
            username=username,
            organization=organization,
            defaults={"role": role},
        )
        user.set_password(self.USER_PASSWORD)
        user.save()

    def create_rhq_users(self):
        for region in Region.objects.all():
            organization = Organization.objects.get(
                organization_type=OrganizationTypes.REGIONAL_HEADQUARTERS,
                region=region,
            )

            # member creation
            role = Role.objects.get(
                organization_type=OrganizationTypes.REGIONAL_HEADQUARTERS,
                name_uz=OrganizationRoleNames.RHQ_ROLE_NAME,
            )
            region_start_name = region.name_uz.split()[0].lower()
            region_end_name = region.name_uz.split()[1].lower()
            region_name = f"{region_start_name}_{region_end_name}"

            username = f"{region_name}_shtab"
            user, _ = User.objects.update_or_create(
                username=username,
                organization=organization,
                defaults={"role": role},
            )
            user.set_password(self.USER_PASSWORD)
            user.save()

    def create_dhq_users(self):
        for district in District.objects.all():
            organization = Organization.objects.get(
                organization_type=OrganizationTypes.DISTRICT_HEADQUARTERS,
                district=district,
            )

            role = Role.objects.get(
                organization_type=OrganizationTypes.DISTRICT_HEADQUARTERS,
                name_uz=OrganizationRoleNames.DHQ_ROLE_NAME,
            )
            district_start_name = district.name_uz.split()[0].lower()
            district_end_name = district.name_uz.split()[1].lower()
            district_name = f"{district_start_name}_{district_end_name}"

            username = f"{district_name}_shtab"
            user, _ = User.objects.update_or_create(
                username=username,
                organization=organization,
                defaults={"role": role},
            )
            user.set_password(self.USER_PASSWORD)
            user.save()

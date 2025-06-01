from django.core.management.base import BaseCommand
from src.apps.core.constants import OrganizationTypes
from src.apps.dictionary.models import District, Region
from src.apps.organization.models import Organization


class Command(BaseCommand):
    help = "Create organziations"

    def handle(self, *args, **kwargs):
        self.create_central_headquarters()
        self.create_regional_headquarters()
        self.create_district_election_committees()

    def create_central_headquarters(self):
        name_uz_of_central_headquarters = "Markaziy Shtab"
        name_ru_of_central_headquarters = "Центральный Штаб"
        Organization.objects.update_or_create(
            organization_type=OrganizationTypes.CENTRAL_HEADQUARTERS,
            defaults={
                "name_uz": name_uz_of_central_headquarters,
                "name_ru": name_ru_of_central_headquarters,
            },
        )

    def create_regional_headquarters(self):
        for region in Region.objects.all():
            name_uz_of_regional_headquarters = f"{region.name_uz.title()} Shtabi"
            Organization.objects.update_or_create(
                region=region,
                organization_type=OrganizationTypes.REGIONAL_HEADQUARTERS,
                defaults={
                    "name_uz": name_uz_of_regional_headquarters,
                },
            )

    def create_district_election_committees(self):
        for district in District.objects.all():
            name_uz_of_district_headquarters = f"{district.name_uz.title()} Shtabi"
            rhq = Organization.objects.get(
                region=district.region,
                organization_type=OrganizationTypes.REGIONAL_HEADQUARTERS,
            )
            Organization.objects.update_or_create(
                district=district,
                organization_type=OrganizationTypes.DISTRICT_HEADQUARTERS,
                defaults={
                    "region_id": district.region_id,
                    "name_uz": name_uz_of_district_headquarters,
                    "parent": rhq,
                },
            )

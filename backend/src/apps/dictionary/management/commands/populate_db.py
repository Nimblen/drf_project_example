import json

from django.conf import settings
from django.core.management.base import BaseCommand
from src.apps.dictionary.models import District, Region

BASE_STATIC = settings.BASE_DIR / "src/static_data/"


class Command(BaseCommand):
    help = "Populate db with dictionary data"

    def add_arguments(self, parser):
        parser.add_argument(
            "-a",
            "--all_fields",
            action="store_true",
            help="Execute all functions",
        )
        parser.add_argument(
            "-rd",
            "--regions_districts",
            action="store_true",
            help="Populates database with Regions and Districts",
        )

    def populate_region_district(self):
        json_file = BASE_STATIC / "regions.json"

        with open(json_file) as file:
            data_list = json.load(file)

        for data in data_list:
            region = data["region"]
            districts = data["districts"]

            region, _ = Region.objects.update_or_create(
                name_uz=region["name_uz"],
                defaults={
                    "name_uz": region["name_uz"],
                    "name_ru": region["name_ru"],
                    "order_number": region["order_number"],
                    "cadastr_id": region["cadastr_id"],
                },
            )

            for district in districts:
                District.objects.update_or_create(
                    name_uz=district["name_uz"],
                    region=region,
                    defaults={
                        "name_uz": district["name_uz"],
                        "name_ru": district["name_ru"],
                        "cadastr_id": district["cadastr_id"],
                        "order_number": district["order_number"],
                    },
                )

    def handle(self, *args, **kwargs):
        if kwargs["regions_districts"] or kwargs["all_fields"]:
            self.populate_region_district()

        self.stdout.write(self.style.SUCCESS("Done!"))

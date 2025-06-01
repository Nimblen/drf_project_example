from drf_lib.errors.exceptions import DomainException
from src.apps.dictionary.models import District


def validate_region_of_district(district_id, region_id, code=1002):
    if not District.objects.filter(id=district_id, region_id=region_id).exists():
        raise DomainException(code)

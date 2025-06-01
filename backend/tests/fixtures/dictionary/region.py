import pytest
from src.apps.dictionary.models import Region


@pytest.fixture
def region_queryset():
    return Region.objects

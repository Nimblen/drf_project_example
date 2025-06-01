import pytest
from src.apps.dictionary.models import District


@pytest.fixture
def district_queryset():
    return District.objects

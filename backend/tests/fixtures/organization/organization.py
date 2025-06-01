import pytest
from src.apps.organization.models import Organization


@pytest.fixture
def organization_queryset():
    return Organization.objects

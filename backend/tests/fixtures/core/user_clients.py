import pytest
from src.apps.dictionary.models import District, Region
from tests.fixtures.user import client_factory, login_factory


@pytest.fixture
def chq_client(chq_user, api_client):
    access_data = login_factory(chq_user, api_client)
    return client_factory(access_data, chq_user)


@pytest.fixture
def rhq_client(rhq_user, api_client):
    def get_rhq_client(region=Region.objects.first()):
        user = rhq_user(region)
        access_data = login_factory(user, api_client)
        return client_factory(access_data, user)

    return get_rhq_client


@pytest.fixture
def dhq_client(dhq_user, api_client):
    def get_dhq_client(district=District.objects.first()):
        user = dhq_user(district)
        access_data = login_factory(user, api_client)
        return client_factory(access_data, user)

    return get_dhq_client

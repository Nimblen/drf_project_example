import uuid

import pytest
from rest_framework.test import APIClient
from src.apps.dictionary.models import District, Region
from src.apps.user.management.commands.add_users import Command as user_create_command
from src.apps.user.models import User


def login_factory(user, api_client, password=user_create_command.USER_PASSWORD):
    payload = dict(
        username=user.username,
        password=password,
    )
    response = api_client.post("/api/user/login/", payload)
    return response.json()


def client_factory(user_access_data, user):
    client = APIClient(
        headers={"Authorization": f"Bearer {user_access_data['access']}"}
    )
    client.user = user
    return client


@pytest.fixture
def chq_user():
    username = "msk_shtab"
    return User.objects.get(username=username)


@pytest.fixture
def rhq_user():
    def get_rhq_user(region=Region.objects.first()):
        region_start_name = region.name_uz.split()[0].lower()
        region_end_name = region.name_uz.split()[1].lower()
        region_name = f"{region_start_name}_{region_end_name}"

        username = f"{region_name}_shtab"
        return User.objects.get(username=username)

    return get_rhq_user


@pytest.fixture
def dhq_user():
    def get_dhq_user(district=District.objects.first()):
        district_start_name = district.name_uz.split()[0].lower()
        district_end_name = district.name_uz.split()[1].lower()
        district_name = f"{district_start_name}_{district_end_name}"

        username = f"{district_name}_shtab"
        return User.objects.get(username=username)

    return get_dhq_user

    
@pytest.fixture
def random_username():
    def _random_username():
        return str(uuid.uuid4())

    return _random_username


@pytest.fixture
def add_user(random_username):
    def _add_user(organization, user_role):
        return User.objects.create(
            username=random_username(),
            role=user_role,
            organization=organization,
        )

    return _add_user


@pytest.fixture
def user_queryset():
    return User.objects
    
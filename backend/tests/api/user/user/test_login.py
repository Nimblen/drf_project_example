import pytest
from src.apps.dictionary.models import District, Region
from src.errors import USER_ERRORS

from src.apps.user.management.commands.add_users import Command as user_create_command

@pytest.mark.django_db
def test_user_login(chq_user, rhq_user, dhq_user, api_client, user_base_url):
    random_region = Region.objects.first()
    random_district = District.objects.first()

    users_to_login = [
        {
            "username": chq_user.username,
            "password": user_create_command.USER_PASSWORD,
        },
        {
            "username": rhq_user(random_region).username,
            "password": user_create_command.USER_PASSWORD,
        },
        {
            "username": dhq_user(random_district).username,
            "password": user_create_command.USER_PASSWORD,
        },
    ]
    for payload in users_to_login:
        response = api_client.post(f"{user_base_url}login/", payload)

        assert response.status_code == 200
        assert "access" in response.json()
        assert "refresh" in response.json()


@pytest.mark.django_db
def test_user_login_with_wrong_password(
    chq_user, rhq_user, dhq_user, api_client, user_base_url
):
    random_region = Region.objects.first()
    random_district = District.objects.first()

    users_to_login = [
        {
            "username": chq_user.username,
            "password": "random",
        },
        {
            "username": rhq_user(random_region).username,
            "password": 12312312,
        },
        {
            "username": dhq_user(random_district).username,
            "password": 1,
        },
    ]
    for payload in users_to_login:
        response = api_client.post(
            f"{user_base_url}login/", payload, headers={"Accept-Language": "uz"}
        )
        assert response.status_code == 401
        assert response.json()[0]["code"] == 2000
        assert response.json()[0]["messages"][0] == USER_ERRORS[2000]["uz"]

import pytest
from tests.fixtures.user import login_factory

# Positive
# 1. all user types updates only its password
# Negative
# 1. all user types updates password with wrong payload


# POSITIVE CASES
@pytest.mark.parametrize(
    "user_client_name, payload",
    [
        (
            "chq_client",
            {
                "username": "updated_chq_user",
                "password": "updatedpassword",
                "password_2": "updatedpassword",
            },
        ),
        (
            "rhq_client",
            {
                "username": "updated_rhq_user",
                "password": "updatedpassword",
                "password_2": "updatedpassword",
            },
        ),
        (
            "dhq_client",
            {
                "username": "updated_dhq_user",
                "password": "updatedpassword",
                "password_2": "updatedpassword",
            },
        ),
    ],
)
@pytest.mark.django_db
def test_users_updating_password_and_username(
    user_client_name, payload, request, api_client, user_queryset, user_base_url
):
    if user_client_name.startswith("chq"):
        user_client = request.getfixturevalue(user_client_name)
    else:
        user_client = request.getfixturevalue(user_client_name)()

    user_id = user_client.user.id
    response = user_client.patch(f"{user_base_url}{user_id}/", payload)

    assert response.status_code == 200

    updated_user = user_queryset.get(username=payload["username"])
    access_response = login_factory(updated_user, api_client, payload["password"])

    assert access_response.get("access") is not None


# NEGATIVE CASES
@pytest.mark.parametrize(
    "user_client, password_payload, status_code, domain_error_code",
    [
        (
            "chq_client",
            {"password": "updated"},
            200,
            None,
        ),
        ("rhq_client", {"password": "updated", "password_2": "simple"}, 400, 2005),
        ("dhq_client", {"username": "yakkasaroy_tumani_shtab"}, 400, 2006),
    ],
)
@pytest.mark.django_db
def test_users_updating_by_wrong_username_password(
    user_client,
    password_payload,
    status_code,
    domain_error_code,
    request,
    user_base_url,
):
    if user_client.startswith("chq"):
        user_client = request.getfixturevalue(user_client)
    else:
        user_client = request.getfixturevalue(user_client)()

    user_id = user_client.user.id
    response = user_client.patch(f"{user_base_url}{user_id}/", password_payload)

    assert response.status_code == status_code

    if response.status_code == 200:
        assert response.json()["id"] == user_id
    else:
        assert response.json()[0]["code"] == domain_error_code

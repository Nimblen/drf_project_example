import pytest

# Positive test cases
# 1. chq can update any official
# 2. rhq and dhq can update its own organization official

# Negative test cases
# 1. rhq and dhq can't update other organization official


# Positive
@pytest.mark.django_db
def test_chq_user_updates_any_official(
    chq_client, rhq_user, dhq_user, official_factory, official_base_url
):
    chq_official = official_factory.create(organization=chq_client.user.organization)
    rhq_official = official_factory.create(organization=rhq_user().organization)
    dhq_official = official_factory.create(organization=dhq_user().organization)

    officials = [chq_official, rhq_official, dhq_official]

    for official in officials:
        payload = {
            "first_name": "John",
            "middle_name": "Doe",
            "last_name": "updated",
            "phone_number": "+998901234567",
            "place_of_work": "Tashkent city",
            "passport_serial": "AA1234567",
        }
        response = chq_client.patch(f"{official_base_url}{official.id}/", payload)

        assert response.status_code == 200
        assert all(response.json()[key] == value for key, value in payload.items())


@pytest.mark.parametrize("user_client_name", ["rhq_client", "dhq_client"])
@pytest.mark.django_db
def test_rhq_dhq_user_updates_own_official(
    user_client_name, request, official_factory, official_base_url
):
    user_client = request.getfixturevalue(user_client_name)()
    official = official_factory.create(organization=user_client.user.organization)

    payload = {
        "first_name": "John",
        "middle_name": "Doe",
        "last_name": "updated",
        "phone_number": "+998901234567",
        "place_of_work": "Tashkent city",
        "passport_serial": "AA1234567",
    }
    response = user_client.patch(f"{official_base_url}{official.id}/", payload)

    assert response.status_code == 200
    assert all(response.json()[key] == value for key, value in payload.items())


# Negative
@pytest.mark.parametrize("user_client_name", ["rhq_client", "dhq_client"])
@pytest.mark.django_db
def test_rhq_dhq_user_updates_other_organization_official(
    user_client_name, request, official_factory, official_base_url
):
    user_client = request.getfixturevalue(user_client_name)()
    official = official_factory.create()

    payload = {
        "first_name": "John",
        "middle_name": "Doe",
        "last_name": "updated",
        "phone_number": "+998901234567",
        "place_of_work": "Tashkent city",
        "passport_serial": "AA1234567",
    }
    response = user_client.patch(f"{official_base_url}{official.id}/", payload)

    assert response.status_code == 404

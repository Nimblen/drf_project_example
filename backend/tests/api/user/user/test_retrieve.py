import pytest

# POSITIVE
# write scenarios to retrieve user for all user types
# 1. chq user can retrieve any user
# 2. rhq user can retrieve himself and related dhq users
# 3. dhq user can retrieve himself and users in the same organization

# NEGATIVE
# 1. rhq user cannot retrieve chq user
# 2. rhq user cannot retrieve dhq user from another region
# 3. dhq user cannot retrieve rhq user


# POSITIVE
@pytest.mark.parametrize("user", ["rhq_user", "dhq_user"])
@pytest.mark.django_db
def test_chq_user_retrieves_any_user(user, chq_client, request, user_base_url):
    user = request.getfixturevalue(user)()
    response = chq_client.get(f"{user_base_url}{user.id}/")

    assert response.status_code == 200
    assert response.json()["id"] == user.id


@pytest.mark.django_db
def test_rhq_user_retrieves_related_dhq_users(
    rhq_client, district_queryset, dhq_user, user_base_url
):
    rhq_client = rhq_client()
    region = rhq_client.user.organization.region
    district = district_queryset.filter(region=region).first()
    dhq_user = dhq_user(district)

    response = rhq_client.get(f"{user_base_url}{dhq_user.id}/")
    assert response.status_code == 200
    assert response.json()["id"] == dhq_user.id


@pytest.mark.django_db
def test_dhq_user_retrieves_users_in_same_organization(
    dhq_client, user_factory, user_base_url
):
    dhq_client = dhq_client()
    new_user = user_factory.create(
        organization=dhq_client.user.organization,
        role=dhq_client.user.role,
    )

    response = dhq_client.get(f"{user_base_url}{new_user.id}/")
    assert response.status_code == 200


# NEGATIVE
@pytest.mark.django_db
def test_rhq_user_cannot_retrieve_chq_user(rhq_client, chq_user, user_base_url):
    response = rhq_client().get(f"{user_base_url}{chq_user.id}/")

    assert response.status_code == 404


@pytest.mark.django_db
def test_rhq_user_cannot_retrieve_dhq_user_from_another_region(
    rhq_client, district_queryset, dhq_user, user_base_url
):
    rhq_client = rhq_client()
    region = rhq_client.user.organization.region
    district = district_queryset.exclude(region=region).first()
    dhq_user = dhq_user(district)

    response = rhq_client.get(f"{user_base_url}{dhq_user.id}/")

    assert response.status_code == 404


@pytest.mark.django_db
def test_dhq_user_cannot_retrieve_rhq_user(dhq_client, rhq_user, user_base_url):
    response = dhq_client().get(f"{user_base_url}{rhq_user().id}/")

    assert response.status_code == 404

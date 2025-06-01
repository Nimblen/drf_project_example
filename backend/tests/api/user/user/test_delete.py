import pytest

# Positive
# 1. chq user deletes any users
# 2. rhq user deletes any related dhq user
# Negative
# 1. chq user cannot delete himself
# 2. rhq user cannot delete himself and not related dhq
# 3. dhq cannot delete user


# POSITIVE
@pytest.mark.parametrize("user", ["rhq_user", "dhq_user"])
@pytest.mark.django_db
def test_chq_user_deletes_any_user(user, chq_client, request, user_base_url):
    user = request.getfixturevalue(user)()
    response = chq_client.delete(f"{user_base_url}{user.id}/")

    assert response.status_code == 204


@pytest.mark.django_db
def test_rhq_user_deletes_any_related_dhq_user(
    rhq_client, district_queryset, dhq_user, user_base_url
):
    region = rhq_client().user.organization.region
    district = district_queryset.filter(region=region).first()
    dhq_user = dhq_user(district)

    response = rhq_client().delete(f"{user_base_url}{dhq_user.id}/")

    assert response.status_code == 204


# NEGATIVE
@pytest.mark.django_db
def test_chq_user_cannot_delete_himself(chq_client, user_base_url):
    response = chq_client.delete(f"{user_base_url}{chq_client.user.id}/")

    assert response.status_code == 404
    assert response.json()[0]["code"] == 1000


@pytest.mark.django_db
def test_rhq_user_cannot_delete_himself_and_not_related_dhq_user(
    rhq_client, district_queryset, dhq_user, user_base_url
):
    rhq_client = rhq_client()
    region = rhq_client.user.organization.region    
    district = district_queryset.exclude(region=region).first()
    dhq_user = dhq_user(district)

    response = rhq_client.delete(f"{user_base_url}{dhq_user.id}/")

    assert response.status_code == 404
    assert response.json()[0]["code"] == 1000

    response = rhq_client.delete(f"/api/user/{rhq_client.user.id}/")

    assert response.status_code == 404
    assert response.json()[0]["code"] == 1000


@pytest.mark.parametrize("user", ["rhq_user", "dhq_user"])
@pytest.mark.django_db
def test_dhq_user_cannot_delete_any_user(user, dhq_client, request, user_base_url):
    user = request.getfixturevalue(user)()
    response = dhq_client().delete(f"{user_base_url}{user.id}/")

    assert response.status_code == 403
    assert response.json()[0]["code"] == 1001

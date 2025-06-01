import pytest
from src.apps.core.constants import OrganizationTypes

# Positive test cases
# 1. chq can update any organization
# 2. rhq can update related dhq
# 3. dhq can update itself

# Negative test cases
# 1. rhq can not update another region's dhq
# 2. dhq can not update another organization


# Positive
@pytest.mark.django_db
def test_chq_can_update_any_organization(
    chq_client, organization_queryset, organization_base_url
):
    payload = {"phone_number": "+998556667744", "address": "Tashkent, Uzbekistan"}

    any_organization = organization_queryset.first()

    response = chq_client.patch(
        f"{organization_base_url}{any_organization.id}/",
        data=payload,
    )
    assert response.status_code == 200
    assert response.json()["phone_number"] == payload["phone_number"]
    assert response.json()["address"] == payload["address"]


@pytest.mark.django_db
def test_rhq_can_update_related_dhq(
    rhq_client, organization_queryset, organization_base_url
):
    payload = {"phone_number": "+998556667744", "address": "Tashkent, Uzbekistan"}

    rhq_client = rhq_client()

    related_dhq = organization_queryset.filter(
        parent=rhq_client.user.organization
    ).first()

    response = rhq_client.patch(
        f"{organization_base_url}{related_dhq.id}/",
        data=payload,
    )
    assert response.status_code == 200
    assert response.json()["phone_number"] == payload["phone_number"]
    assert response.json()["address"] == payload["address"]

    response = rhq_client.patch(
        f"{organization_base_url}{rhq_client.user.organization.id}/",
        data=payload,
    )
    assert response.status_code == 200
    assert response.json()["phone_number"] == payload["phone_number"]
    assert response.json()["address"] == payload["address"]


@pytest.mark.django_db
def test_dhq_can_update_itself(dhq_client, organization_base_url):
    payload = {"phone_number": "+998556667744", "address": "Tashkent, Uzbekistan"}

    dhq_client = dhq_client()

    response = dhq_client.patch(
        f"{organization_base_url}{dhq_client.user.organization.id}/",
        data=payload,
    )
    assert response.status_code == 200
    assert response.json()["phone_number"] == payload["phone_number"]
    assert response.json()["address"] == payload["address"]


# Negative
@pytest.mark.django_db
def test_rhq_can_not_update_another_region_dhq(
    rhq_client, organization_queryset, organization_base_url
):
    payload = {"phone_number": "+998556667744", "address": "Tashkent, Uzbekistan"}

    rhq_client = rhq_client()

    another_dhq = organization_queryset.exclude(
        parent=rhq_client.user.organization.id,
        organization_type=OrganizationTypes.DISTRICT_HEADQUARTERS,
    ).first()

    response = rhq_client.patch(
        f"{organization_base_url}{another_dhq.id}/",
        data=payload,
    )
    assert response.status_code == 404


@pytest.mark.django_db
def test_dhq_can_not_update_another_organization(
    dhq_client, organization_queryset, organization_base_url
):
    payload = {"phone_number": "+998556667744", "address": "Tashkent, Uzbekistan"}

    dhq_client = dhq_client()

    another_organization = organization_queryset.exclude(
        id=dhq_client.user.organization.id
    ).first()

    response = dhq_client.patch(
        f"{organization_base_url}{another_organization.id}/",
        data=payload,
    )
    assert response.status_code == 404

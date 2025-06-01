import pytest
from src.apps.core.constants import OrganizationTypes

# Positive test cases
# 1. chq can retrieve any organization
# 2. rhq can retrieve related dhq and itself
# 3. dhq can retrieve itself

# Negative test cases
# 1. rhq can not retrieve another region's dhq
# 2. dhq can not retrieve another organization


# Positive
@pytest.mark.django_db
def test_chq_can_retrieve_any_organization(
    chq_client, organization_queryset, organization_base_url
):
    organization = organization_queryset.first()
    response = chq_client.get(f"{organization_base_url}{organization.id}/")
    assert response.status_code == 200
    assert response.json()["id"] == organization.id


@pytest.mark.django_db
def test_rhq_can_retrieve_related_dhq_and_itself(
    rhq_client, organization_queryset, organization_base_url
):
    rhq_client = rhq_client()

    related_dhq = organization_queryset.filter(
        parent=rhq_client.user.organization
    ).first()

    response = rhq_client.get(f"{organization_base_url}{related_dhq.id}/")
    assert response.status_code == 200
    assert response.json()["id"] == related_dhq.id

    response = rhq_client.get(
        f"{organization_base_url}{rhq_client.user.organization.id}/"
    )
    assert response.status_code == 200
    assert response.json()["id"] == rhq_client.user.organization.id


@pytest.mark.django_db
def test_dhq_can_retrieve_itself(dhq_client, organization_base_url):
    dhq_client = dhq_client()

    response = dhq_client.get(
        f"{organization_base_url}{dhq_client.user.organization.id}/"
    )
    assert response.status_code == 200
    assert response.json()["id"] == dhq_client.user.organization.id


# Negative
@pytest.mark.django_db
def test_rhq_can_not_retrieve_another_region_dhq(
    rhq_client, organization_queryset, organization_base_url
):
    rhq_client = rhq_client()

    another_dhq = organization_queryset.exclude(
        parent=rhq_client.user.organization.id,
        organization_type=OrganizationTypes.DISTRICT_HEADQUARTERS,
    ).first()

    response = rhq_client.get(f"{organization_base_url}{another_dhq.id}/")
    assert response.status_code == 404


@pytest.mark.django_db
def test_dhq_can_not_retrieve_another_organization(
    dhq_client, organization_queryset, organization_base_url
):
    dhq_client = dhq_client()

    another_organization = organization_queryset.exclude(
        id=dhq_client.user.organization.id
    ).first()

    response = dhq_client.get(f"{organization_base_url}{another_organization.id}/")
    assert response.status_code == 404

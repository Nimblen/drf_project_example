import pytest
from src.apps.core.constants import OrganizationTypes

# Positive test cases
# 1. chq can list any organization
# 2. rhq can list related dhq
# 3. dhq can list only itself

# Negative test cases
# 1. rhq can not list another region's dhq
# 2. dhq can not list another organization


# Positive
@pytest.mark.django_db
def test_chq_can_list_any_organization(
    chq_client, organization_queryset, organization_base_url
):
    organizations_count = organization_queryset.count()

    response = chq_client.get(organization_base_url)
    assert response.status_code == 200
    assert len(response.json()) == organizations_count


@pytest.mark.django_db
def test_rhq_can_list_related_dhq(
    rhq_client, organization_queryset, organization_base_url
):
    rhq_client = rhq_client()

    organizations_count = organization_queryset.filter(
        organization_type=OrganizationTypes.DISTRICT_HEADQUARTERS,
        parent=rhq_client.user.organization,
    ).count()

    response = rhq_client.get(organization_base_url)
    assert response.status_code == 200
    assert len(response.json()) == organizations_count + 1  # including rhq


@pytest.mark.django_db
def test_dhq_can_list_itself(dhq_client, organization_base_url):
    dhq_client = dhq_client()

    response = dhq_client.get(organization_base_url)
    assert response.status_code == 200
    assert len(response.json()) == 1


# Negative
@pytest.mark.django_db
def test_rhq_can_not_list_another_region_dhq(
    rhq_client, organization_queryset, organization_base_url
):
    rhq_client = rhq_client()

    another_rhq = organization_queryset.exclude(
        parent=rhq_client.user.organization.id
    ).first()

    response = rhq_client.get(f"{organization_base_url}?parent={another_rhq.id}")
    assert response.status_code == 200
    assert len(response.json()) == 0


@pytest.mark.django_db
def test_dhq_can_not_list_another_organization(
    dhq_client, organization_queryset, organization_base_url
):
    dhq_client = dhq_client()

    another_organization = organization_queryset.exclude(
        id=dhq_client.user.organization.id
    ).first()

    response = dhq_client.get(
        f"{organization_base_url}?parent={another_organization.id}"
    )
    assert response.status_code == 200
    assert len(response.json()) == 0

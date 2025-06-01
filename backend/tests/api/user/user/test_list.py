import pytest
from src.apps.core.constants import OrganizationTypes

# POSITIVE
# 1. chq user can list all users
# 2. rhq user can list all users in his organization and region
# 3. dhq user can list all users in his organization

# NEGATIVE
# 1. rhq user cannot list users from another region
# 2. dhq user cannot list users from another organization


@pytest.mark.django_db
def test_chq_user_lists_all_users(chq_client, user_queryset, user_base_url):
    response = chq_client.get(f"{user_base_url}?page_size=5000")

    response_data = response.json()

    assert response.status_code == 200
    assert (
        len(response_data["results"]) == user_queryset.all().count() - 1
    )  # to exclude the chq user


@pytest.mark.django_db
def test_rhq_user_lists_all_users_in_his_organization_and_region(
    rhq_client,
    district_queryset,
    dhq_client,
    check_dict_in_list_has_attribute,
    user_base_url,
):
    rhq_client = rhq_client()
    region = rhq_client.user.organization.region
    district = district_queryset.filter(region=region).first()
    dhq_user = dhq_client(district).user

    response = rhq_client.get(user_base_url)

    assert response.status_code == 200
    assert (
        check_dict_in_list_has_attribute(
            response.json(),
            "organization_type",
            [
                OrganizationTypes.REGIONAL_HEADQUARTERS,
                OrganizationTypes.DISTRICT_HEADQUARTERS,
            ],
        )
        == True
    )

    response = rhq_client.get(
        f"{user_base_url}?organization={dhq_user.organization.id}"
    )
    assert response.status_code == 200
    assert (
        check_dict_in_list_has_attribute(
            response.json(),
            "organization_type",
            [OrganizationTypes.DISTRICT_HEADQUARTERS],
        )
        == True
    )


@pytest.mark.django_db
def test_dhq_user_lists_all_users_in_his_organization(
    dhq_client, check_dict_in_list_has_attribute, user_factory, user_base_url
):
    dhq_client = dhq_client()

    users_count = 5

    user_factory.create_batch(
        users_count,
        organization=dhq_client.user.organization,
        role=dhq_client.user.role,
    )

    response = dhq_client.get(user_base_url)
    response_data = response.json()
    assert response.status_code == 200
    assert len(response_data) == users_count
    assert (
        check_dict_in_list_has_attribute(
            response_data,
            "organization_type",
            [OrganizationTypes.DISTRICT_HEADQUARTERS],
        )
        == True
    )


# NEGATIVE
@pytest.mark.django_db
def test_rhq_user_cannot_list_users_from_another_region(
    rhq_client, district_queryset, organization_queryset, user_base_url
):
    rhq_client = rhq_client()
    region = rhq_client.user.organization.region
    district = district_queryset.exclude(region=region).first()

    another_dhq_organization = organization_queryset.filter(
        district=district, organization_type=OrganizationTypes.DISTRICT_HEADQUARTERS
    ).first()

    response = rhq_client.get(
        f"{user_base_url}?organization={another_dhq_organization.id}"
    )
    assert response.status_code == 200
    assert len(response.json()) == 0


@pytest.mark.django_db
def test_dhq_user_cannot_list_users_from_another_organization(
    dhq_client, organization_queryset, user_base_url
):
    dhq_client = dhq_client()
    another_dhq_organization = organization_queryset.exclude(
        id=dhq_client.user.organization.id
    ).first()

    response = dhq_client.get(
        f"{user_base_url}?organization={another_dhq_organization.id}"
    )
    assert response.status_code == 200
    assert len(response.json()) == 0

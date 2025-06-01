import pytest

# Positive test cases
# 1. chq can list all officials
# 2. rhq can list its own organization officials and related dhq officials
# 3. dhq can list its own organization officials

# Negative test cases
# 1. rhq and dhq can't list other organization officials


@pytest.mark.django_db
def test_chq_can_list_all_officials(chq_client, official_factory, official_base_url):
    # Create 3 officials
    officials_count = 3
    official_factory.create_batch(officials_count)

    response = chq_client.get(official_base_url)

    assert response.status_code == 200
    assert len(response.data) == officials_count


@pytest.mark.django_db
def test_rhq_can_list_its_own_organization_officials_and_related_dhq_officials(
    rhq_client, official_factory, organization_queryset, official_base_url
):
    rhq_client = rhq_client()
    # Create 3 officials
    officials_count = 3
    official_factory.create_batch(
        officials_count, organization=rhq_client.user.organization
    )

    # Create officials for related dhq
    related_dhq = organization_queryset.filter(
        parent=rhq_client.user.organization
    ).first()
    official_factory.create_batch(officials_count, organization=related_dhq)

    response = rhq_client.get(official_base_url)
    assert response.status_code == 200
    assert len(response.data) == officials_count * 2

    response = rhq_client.get(
        f"{official_base_url}?organization={rhq_client.user.organization.id}"
    )
    assert response.status_code == 200
    assert len(response.data) == officials_count


@pytest.mark.django_db
def test_dhq_can_list_its_own_organization_officials(
    dhq_client, official_factory, official_base_url
):
    dhq_client = dhq_client()
    # Create 3 officials
    officials_count = 3
    official_factory.create_batch(
        officials_count, organization=dhq_client.user.organization
    )

    response = dhq_client.get(official_base_url)
    assert response.status_code == 200
    assert len(response.data) == officials_count


# Negative test cases


@pytest.mark.parametrize("user_client", ["rhq_client", "dhq_client"])
@pytest.mark.django_db
def test_rhq_and_dhq_can_not_list_other_organization_officials(
    user_client, official_factory, organization_queryset, request, official_base_url
):
    user_client = request.getfixturevalue(user_client)()
    # Create 3 officials
    officials_count = 3
    official_factory.create_batch(
        officials_count,
        organization=organization_queryset.exclude(
            id=user_client.user.organization.id
        ).first(),
    )

    response = user_client.get(official_base_url)
    assert response.status_code == 200
    assert len(response.data) == 0

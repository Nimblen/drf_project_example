import pytest

# Positive test cases
# 1. chq can retrieve all officials
# 2. rhq can retrieve its own organization officials and related dhq officials
# 3. dhq can retrieve its own organization officials

# Negative test cases
# 1. rhq and dhq can't retrieve other organization officials


@pytest.mark.django_db
def test_chq_can_retrieve_all_officials(
    chq_client,
    official_factory,
    organization_queryset,
    rhq_user,
    dhq_user,
    official_base_url,
):
    chq_official = official_factory.create(organization=chq_client.user.organization)
    rhq = organization_queryset.filter(
        organization_type=rhq_user().organization.organization_type
    ).first()
    dhq = organization_queryset.filter(
        organization_type=dhq_user().organization.organization_type
    ).first()
    rhq_official = official_factory.create(organization=rhq)
    dhq_official = official_factory.create(organization=dhq)

    response = chq_client.get(f"{official_base_url}{chq_official.id}/")
    assert response.status_code == 200
    assert response.data["id"] == chq_official.id

    response = chq_client.get(f"{official_base_url}{rhq_official.id}/")
    assert response.status_code == 200
    assert response.data["id"] == rhq_official.id

    response = chq_client.get(f"{official_base_url}{dhq_official.id}/")
    assert response.status_code == 200
    assert response.data["id"] == dhq_official.id


@pytest.mark.django_db
def test_rhq_can_retrieve_its_own_organization_officials_and_related_dhq_officials(
    rhq_client, official_factory, organization_queryset, official_base_url
):
    rhq_client = rhq_client()
    rhq_official = official_factory.create(organization=rhq_client.user.organization)
    related_dhq = organization_queryset.filter(
        parent=rhq_client.user.organization
    ).first()
    dhq_official = official_factory.create(organization=related_dhq)

    response = rhq_client.get(f"{official_base_url}{rhq_official.id}/")
    assert response.status_code == 200
    assert response.data["id"] == rhq_official.id

    response = rhq_client.get(f"{official_base_url}{dhq_official.id}/")
    assert response.status_code == 200
    assert response.data["id"] == dhq_official.id


@pytest.mark.django_db
def test_dhq_can_retrieve_its_own_organization_officials(
    dhq_client, official_factory, official_base_url
):
    dhq_client = dhq_client()
    dhq_official = official_factory.create(organization=dhq_client.user.organization)

    response = dhq_client.get(f"{official_base_url}{dhq_official.id}/")
    assert response.status_code == 200
    assert response.data["id"] == dhq_official.id


# Negative
@pytest.mark.parametrize("user_client_name", ["rhq_client", "dhq_client"])
@pytest.mark.django_db
def test_rhq_and_dhq_can_not_retrieve_other_organization_officials(
    user_client_name,
    request,
    official_factory,
    organization_queryset,
    official_base_url,
):
    user_client = request.getfixturevalue(user_client_name)()
    official = official_factory.create(
        organization=organization_queryset.exclude(
            id=user_client.user.organization.id
        ).first(),
    )

    response = user_client.get(f"{official_base_url}{official.id}/")

    assert response.status_code == 404

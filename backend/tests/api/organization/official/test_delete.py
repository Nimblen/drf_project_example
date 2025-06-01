import pytest

# Positive test cases
# 1. chq user can delete any official
# 2. rhq and dhq users can delete its own organization official

# Negative test cases
# 1. rhq and dhq users can't delete other organization official


# Positive
@pytest.mark.django_db
def test_chq_user_deletes_any_official(
    chq_client, rhq_user, dhq_user, official_factory, official_base_url
):
    chq_official = official_factory.create(organization=chq_client.user.organization)
    rhq_official = official_factory.create(organization=rhq_user().organization)
    dhq_official = official_factory.create(organization=dhq_user().organization)

    officials = [chq_official, rhq_official, dhq_official]

    for official in officials:
        response = chq_client.delete(f"{official_base_url}{official.id}/")

        assert response.status_code == 204


@pytest.mark.parametrize("user_client_name", ["rhq_client", "dhq_client"])
@pytest.mark.django_db
def test_rhq_dhq_user_deletes_own_official(
    user_client_name, request, official_factory, official_base_url
):
    user_client = request.getfixturevalue(user_client_name)()
    official = official_factory.create(organization=user_client.user.organization)

    response = user_client.delete(f"{official_base_url}{official.id}/")

    assert response.status_code == 204


# Negative
@pytest.mark.parametrize("user_client_name", ["rhq_client", "dhq_client"])
@pytest.mark.django_db
def test_rhq_dhq_user_deletes_other_organization_official(
    user_client_name, request, official_factory, official_base_url
):
    user_client = request.getfixturevalue(user_client_name)()
    official = official_factory.create()

    response = user_client.delete(f"{official_base_url}{official.id}/")

    assert response.status_code == 404

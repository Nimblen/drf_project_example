import pytest
from src.apps.core.constants import OrganizationTypes

# User creation scenarios
# Positive
# 1. When chq user creates user for all organizations(chq, rhq, dhq)
# 2. When rhq user creates user for itself and its related dhq
# 3. When dhq user creates user for itself
# Negative
# 1. When chq user creates user with wrong payload
# 2. When rhq user creates user for dhq from another region
# 3. When dhq user creates user for other organization


# POSITIVE CASES
@pytest.mark.django_db
def test_central_headquarters_creating_user(
    chq_client, organization_queryset, user_base_url
):
    chq = organization_queryset.get(
        organization_type=OrganizationTypes.CENTRAL_HEADQUARTERS
    )
    rhq = organization_queryset.filter(
        organization_type=OrganizationTypes.REGIONAL_HEADQUARTERS
    ).first()
    dhq = organization_queryset.filter(
        organization_type=OrganizationTypes.DISTRICT_HEADQUARTERS
    ).first()

    payloads = [
        {
            "username": "central_user",
            "password": "simplepassword",
            "password_2": "simplepassword",
            "organization": chq.id,
        },
        {
            "username": "region_user",
            "password": "simplepassword",
            "password_2": "simplepassword",
            "organization": rhq.id,
        },
        {
            "username": "district_user",
            "password": "simplepassword",
            "password_2": "simplepassword",
            "organization": dhq.id,
        },
    ]

    for payload in payloads:
        response = chq_client.post(user_base_url, payload)
        organization_id = payload["organization"]

        assert response.status_code == 201
        assert response.json()["organization"] == organization_id


@pytest.mark.django_db
def test_regional_headquarters_creating_user(
    rhq_client, organization_queryset, user_base_url
):
    rhq = rhq_client().user.organization
    related_dhq = organization_queryset.filter(
        organization_type=OrganizationTypes.DISTRICT_HEADQUARTERS,
        parent=rhq,
    ).first()

    rhq_client = rhq_client(rhq.region)

    payloads = [
        {
            "username": "region_user",
            "password": "simplepassword",
            "password_2": "simplepassword",
            "organization": rhq.id,
        },
        {
            "username": "district_user",
            "password": "simplepassword",
            "password_2": "simplepassword",
            "organization": related_dhq.id,
        },
    ]

    for payload in payloads:
        response = rhq_client.post(user_base_url, payload)
        organization_id = payload["organization"]

        assert response.status_code == 201
        assert response.json()["organization"] == organization_id


@pytest.mark.django_db
def test_district_headquarters_creating_user(
    dhq_client, organization_queryset, user_base_url
):
    dhq = organization_queryset.filter(
        organization_type=OrganizationTypes.DISTRICT_HEADQUARTERS
    ).first()

    dhq_client = dhq_client(dhq.region)

    payloads = [
        {
            "username": "region_user",
            "password": "simplepassword",
            "password_2": "simplepassword",
            "organization": dhq.id,
        },
    ]

    for payload in payloads:
        response = dhq_client.post(user_base_url, payload)
        organization_id = payload["organization"]

        assert response.status_code == 201
        assert response.json()["organization"] == organization_id


# NEGATIVE CASES


@pytest.mark.parametrize(
    "payload, status_code, domain_error_code",
    [
        (
            {"username": "wrong_user", "password": "simplepassword"},
            400,
            None,
        ),
        (
            {
                "username": "wrong_user",
                "password": "simplepassword",
                "password_2": "simplepassword_qwd",
            },
            400,
            2005,
        ),
        (
            {
                "username": "yangihayot_tumani_shtab",
                "password": "simplepassword",
                "password_2": "simplepassword",
            },
            400,
            2006,
        ),
    ],
)
@pytest.mark.django_db
def test_central_headquarters_creating_user_with_wrong_payload(
    payload, status_code, domain_error_code, chq_client, user_base_url
):
    organization_id = chq_client.user.organization.id

    payload["organization"] = organization_id

    response = chq_client.post(
        user_base_url, payload, headers={"Accept-Language": "ru"}
    )

    assert response.status_code == status_code
    assert response.json()[0]["code"] == domain_error_code


@pytest.mark.django_db
def test_regional_headquarters_creating_user_for_wrong_organization(
    rhq_client, organization_queryset, user_base_url
):
    rhq = organization_queryset.filter(
        organization_type=OrganizationTypes.REGIONAL_HEADQUARTERS
    ).first()
    another_dhq = (
        organization_queryset.filter(
            organization_type=OrganizationTypes.DISTRICT_HEADQUARTERS
        )
        .exclude(parent=rhq)
        .first()
    )

    rhq_client = rhq_client(rhq.region)

    payload = {
        "username": "district_user",
        "password": "simplepassword",
        "password_2": "simplepassword",
        "organization": another_dhq.id,
    }

    response = rhq_client.post(user_base_url, payload)

    assert response.status_code == 400
    assert response.json()[0]["code"] == 2007


@pytest.mark.django_db
def test_district_headquarters_creating_user_for_wrong_organization(
    dhq_client, organization_queryset, user_base_url
):
    dhq_client = dhq_client()
    dhq_organization = dhq_client.user.organization
    dhq = (
        organization_queryset.exclude(id=dhq_organization.id)
        .filter(organization_type=OrganizationTypes.DISTRICT_HEADQUARTERS)
        .first()
    )

    payload = {
        "username": "central_user",
        "password": "simplepassword",
        "password_2": "simplepassword",
        "organization": dhq.id,
    }

    response = dhq_client.post(user_base_url, payload)

    assert response.status_code == 400
    assert response.json()[0]["code"] == 2007

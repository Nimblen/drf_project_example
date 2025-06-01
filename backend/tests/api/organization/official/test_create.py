import pytest

# Positive test cases
# 1. chq, rhq and dhq users can create official

# Negative test cases
# 1. create official with invalid payload


# Positive
@pytest.mark.parametrize("user_client_name", ["chq_client", "rhq_client", "dhq_client"])
@pytest.mark.django_db
def test_create_officials(user_client_name, request, official_base_url):
    if user_client_name.startswith("chq"):
        user_client = request.getfixturevalue(user_client_name)
    else:
        user_client = request.getfixturevalue(user_client_name)()

    payload = {
        "first_name": "John",
        "middle_name": "Doe",
        "last_name": "Bulatov",
        "phone_number": "+998901234567",
        "place_of_work": "Tashkent city",
        "passport_serial": "AA1234567",
    }
    response = user_client.post(official_base_url, payload)

    assert response.status_code == 201
    assert all(response.json()[key] == value for key, value in payload.items())


# Negative
@pytest.mark.django_db
def test_create_officials_invalid_payload(chq_client, official_base_url):
    payload = {"first_name": "simple"}

    response = chq_client.post(official_base_url, payload)

    required_keys = [
        "middle_name",
        "last_name",
        "passport_serial",
    ]

    response_keys = [error_obj["key"] for error_obj in response.json()]

    assert response.status_code == 400
    assert all([key in response_keys for key in required_keys])

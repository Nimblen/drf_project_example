import pytest
from rest_framework.test import APIClient


@pytest.fixture
def api_client():
    return APIClient()


@pytest.fixture
def base_url():
    return "/api/"


@pytest.fixture
def user_base_url(base_url):
    return base_url + "user/"


@pytest.fixture
def official_base_url(base_url):
    return base_url + "official/"


@pytest.fixture
def organization_base_url(base_url):
    return base_url + "organization/"

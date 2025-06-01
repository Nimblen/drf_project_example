import pytest
from django.conf import settings
from django.core.management import call_command
from drf_lib.actions import add_actions, delete_non_existent_actions
from pytest_factoryboy import register
from tests.factories import OfficialFactory, UserFactory

DATETIME_INPUT_FORMAT = settings.REST_FRAMEWORK.get("DATETIME_INPUT_FORMATS")[0]

# user
register(UserFactory)

# organization
register(OfficialFactory)

from tests.fixtures import *


@pytest.fixture(scope="session", autouse=True)
def populate_all_dictionaries(django_db_setup, django_db_blocker):
    with django_db_blocker.unblock():
        call_command("populate_db", all_fields=True)
        call_command("add_actions")
        call_command("add_organizations")
        call_command("add_roles")
        call_command("add_users")

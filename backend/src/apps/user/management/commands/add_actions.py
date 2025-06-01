from django.conf import settings
from django.core.management.base import BaseCommand
from drf_lib.actions import add_actions, delete_non_existent_actions


class Command(BaseCommand):
    help = "Create or update all actions for viewsets."

    def handle(self, *args, **kwargs):
        action_names_set = set()
        add_actions(settings.API_DIRECTORY, action_names=action_names_set)

        delete_non_existent_actions(action_names_set)

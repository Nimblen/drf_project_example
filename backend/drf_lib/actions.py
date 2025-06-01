import importlib
import inspect
from pathlib import Path

from rest_framework import mixins
from rest_framework.viewsets import GenericViewSet, ViewSet
from src.apps.user.models import Action


def add_actions(folder_path, action_names: set):
    folder_path = Path(folder_path)

    # Iterate over the folder
    for entry in folder_path.iterdir():
        # Skip __init__.py and __pycache__ files
        if entry.name in ("__init__.py", "__pycache__"):
            continue

        if entry.is_file() and entry.suffix == ".py":
            file_name = entry.as_posix().replace(".py", "").replace("/", ".")
            module = importlib.import_module(file_name)
            description = module.description

            for name, obj in inspect.getmembers(module):
                # Skip the classes that are not viewsets
                if name in ["ModelViewSet", "GenericViewSet", "ViewSet"]:
                    continue

                if inspect.isclass(obj):
                    if issubclass(obj, GenericViewSet) or issubclass(obj, ViewSet):
                        viewset_actions = list()
                        custom_actions = getattr(obj, "custom_actions", [])

                        VIEWSET_ACTIONS_MAP = {
                            "create": mixins.CreateModelMixin,
                            "retrieve": mixins.RetrieveModelMixin,
                            "update": mixins.UpdateModelMixin,
                            # "partial_update": mixins.UpdateModelMixin, # update is enough
                            "destroy": mixins.DestroyModelMixin,
                            "list": mixins.ListModelMixin,
                        }

                        start_name = obj.start_name
                        for action_name, mixin_class in VIEWSET_ACTIONS_MAP.items():
                            if issubclass(obj, mixin_class):
                                action_name_pattern = f"{start_name}_{action_name}"
                                viewset_actions.append(
                                    {
                                        "name": action_name_pattern,
                                        **description[action_name_pattern],
                                    }
                                )
                        if len(custom_actions):
                            for action_name in custom_actions:
                                action_name_pattern = f"{start_name}_{action_name}"
                                viewset_actions.append(
                                    {
                                        "name": action_name_pattern,
                                        **description[action_name_pattern],
                                    }
                                )
                        action_names.update(
                            [action["name"] for action in viewset_actions]
                        )
                        for viewset_action in viewset_actions:
                            Action.objects.update_or_create(
                                name=viewset_action.pop("name"), defaults=viewset_action
                            )

        elif entry.is_dir():
            add_actions(entry, action_names=action_names)

    return action_names


def delete_non_existent_actions(action_names):
    Action.objects.exclude(name__in=action_names).delete()

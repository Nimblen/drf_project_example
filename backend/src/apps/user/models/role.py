from django.db import models
from src.apps.core.constants import OrganizationTypes
from src.apps.core.models import NamedModel, TimeStampedModel


class Role(TimeStampedModel, NamedModel):
    organization_type = models.CharField(
        max_length=3,
        choices=OrganizationTypes.ORGANIZATION_TYPE_CHOICES,
        default=OrganizationTypes.CENTRAL_HEADQUARTERS,
        help_text="type of organization role is created for",
    )

    actions = models.ManyToManyField(
        "user.Action",
        related_name="actions_for_role",
        blank=True,
        help_text="list of actions of role",
    )

    def __str__(self) -> str:
        return self.name_uz

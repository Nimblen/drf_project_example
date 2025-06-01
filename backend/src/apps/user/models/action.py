from django.contrib.postgres.fields import ArrayField
from django.db import models
from src.apps.core.constants import OrganizationTypes
from src.apps.core.models import TimeStampedModel


class Action(TimeStampedModel):
    organization_types = ArrayField(
        models.CharField(
            max_length=3,
            choices=OrganizationTypes.ORGANIZATION_TYPE_CHOICES,
            default=OrganizationTypes.CENTRAL_HEADQUARTERS,
        ),
        blank=True,
        null=True,
        help_text="list of organization types action can be granted",
    )
    name = models.CharField(max_length=100, unique=True, help_text="name of action")
    is_active = models.BooleanField(default=True, help_text="is action still valid")
    details = models.JSONField(
        null=True, blank=True, help_text="detailed info about action"
    )

    def __str__(self):
        return self.name

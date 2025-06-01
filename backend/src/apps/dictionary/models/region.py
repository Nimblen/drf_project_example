from django.db import models
from src.apps.core.models import NamedModel, TimeStampedModel


class Region(NamedModel, TimeStampedModel):
    order_number = models.PositiveSmallIntegerField(
        null=True, blank=True, default=0, help_text="order number of region"
    )
    cadastr_id = models.CharField(
        help_text="cadastr_id of region", max_length=50, null=True, blank=True
    )

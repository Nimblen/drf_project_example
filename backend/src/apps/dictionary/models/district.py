from django.db import models
from src.apps.core.models import NamedModel, TimeStampedModel


class District(NamedModel, TimeStampedModel):
    region = models.ForeignKey(
        "dictionary.Region",
        on_delete=models.CASCADE,
        related_name="district_for_region",
        help_text="region of district",
    )
    cadastr_id = models.CharField(
        help_text="cadastr_id of district", max_length=50, null=True, blank=True
    )
    order_number = models.PositiveSmallIntegerField(
        null=True, blank=True, default=0, help_text="order number of district"
    )

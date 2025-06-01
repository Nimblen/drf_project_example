from django.db import models


class TimeStampedModel(models.Model):
    created_at = models.DateTimeField(
        db_index=True, auto_now_add=True, help_text="created time"
    )
    updated_at = models.DateTimeField(auto_now=True, help_text="last updated time")

    class Meta:
        abstract = True
        ordering = ["-created_at", "-updated_at"]

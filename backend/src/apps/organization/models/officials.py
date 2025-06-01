from django.db import models
from src.apps.core.models import TimeStampedModel


class Official(TimeStampedModel):
    first_name = models.CharField(max_length=200, help_text="first name")
    middle_name = models.CharField(max_length=200, help_text="middle name")
    last_name = models.CharField(max_length=200, help_text="last name")
    phone_number = models.CharField(
        max_length=13,
        null=True,
        blank=True,
        help_text="phone number (max 13 characters length)",
    )
    place_of_work = models.CharField(
        max_length=255,
        null=True,
        blank=True,
        help_text="place of work where official is working currently",
    )
    passport_serial = models.CharField(
        max_length=9, help_text="passport serial of official"
    )
    organization = models.ForeignKey(
        "organization.Organization",
        on_delete=models.CASCADE,
        related_name="officials_for_organization",
        help_text="organization of official",
        blank=True,
        null=True,
    )

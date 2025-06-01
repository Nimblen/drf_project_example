from django.db import models
from src.apps.core.constants import (
    ConstraintNames,
    OrganizationTypes,
)
from src.apps.core.models import NamedModel, TimeStampedModel


class Organization(NamedModel, TimeStampedModel):
    region = models.ForeignKey(
        "dictionary.Region",
        on_delete=models.CASCADE,
        related_name="organization_for_region",
        blank=True,
        null=True,
        help_text="region of organization",
    )
    district = models.ForeignKey(
        "dictionary.District",
        on_delete=models.CASCADE,
        related_name="organization_for_district",
        blank=True,
        null=True,
        help_text="district of organization",
    )
    parent = models.ForeignKey(
        "self",
        on_delete=models.CASCADE,
        related_name="organization_for_upper_organization",
        blank=True,
        null=True,
        help_text="upper organization",
    )
    organization_type = models.CharField(
        max_length=3,
        choices=OrganizationTypes.ORGANIZATION_TYPE_CHOICES,
        default=OrganizationTypes.DISTRICT_HEADQUARTERS,
        help_text="type of organization",
    )
    phone_number = models.CharField(
        max_length=13, null=True, blank=True, help_text="phone number of organziation"
    )
    address = models.CharField(
        max_length=255, null=True, blank=True, help_text="address of organization"
    )

    def __str__(self):
        return self.name_uz

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["organization_type"],
                condition=(
                    models.Q(
                        organization_type=OrganizationTypes.CENTRAL_HEADQUARTERS,
                    )
                ),
                name=ConstraintNames.UNIQUE_CENTRAL_HEADQUARTERS_FOR_ORGANIZATIONS,
            ),
            models.UniqueConstraint(
                fields=[
                    "organization_type",
                    "region",
                ],
                condition=models.Q(
                    organization_type=OrganizationTypes.REGIONAL_HEADQUARTERS
                ),
                name=ConstraintNames.UNIQUE_REGIONAL_HEADQUARTERS_FOR_ORGANIZATIONS,
            ),
            models.UniqueConstraint(
                fields=["organization_type", "district"],
                condition=(
                    models.Q(organization_type=OrganizationTypes.DISTRICT_HEADQUARTERS)
                ),
                name=ConstraintNames.UNIQUE_DISTRICT_HEADQUARTERS_FOR_ORGANIZATIONS,
            ),
        ]

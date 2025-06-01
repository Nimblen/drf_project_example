from django.db import models


class NamedModel(models.Model):
    name_ru = models.CharField(
        max_length=200, blank=True, null=True, help_text="name in russian"
    )
    name_uz = models.CharField(max_length=200, help_text="name in uzbek")

    def __str__(self):
        return self.name_uz

    class Meta:
        abstract = True

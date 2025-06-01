from django.contrib.auth.models import (
    AbstractBaseUser,
    BaseUserManager,
    PermissionsMixin,
)
from django.db import models
from src.apps.core.constants import OrganizationTypes
from src.apps.core.models import TimeStampedModel
from src.apps.organization.models import Organization


class UserManager(BaseUserManager):
    def create_user(self, username, password=None, **extra_fields):
        if username is None:
            raise TypeError("username required to login")

        user = self.model(username=username, **extra_fields)
        user.set_password(password)

        user.save(using=self._db)
        return user

    def create_superuser(self, username, password):
        if username is None:
            raise TypeError("username is required to login")
        if password is None:
            raise TypeError("Password is required to login")
        organization, created = Organization.objects.get_or_create(
            organization_type=OrganizationTypes.CENTRAL_HEADQUARTERS,
        )
        user = self.create_user(
            username=username,
            password=password,
            organization=organization,
        )

        user.is_superuser = True
        user.is_staff = True
        user.save(using=self._db)
        return user


class User(AbstractBaseUser, PermissionsMixin, TimeStampedModel):
    username = models.CharField(
        unique=True, db_index=True, max_length=100, help_text="username of user"
    )
    role = models.ForeignKey(
        "user.Role",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="user_for_role",
        help_text="role of user",
    )
    organization = models.ForeignKey(
        "organization.Organization",
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        related_name="user_for_organization",
        help_text="organization of user",
    )

    is_staff = models.BooleanField(default=False)
    is_active = models.BooleanField(default=True, help_text="is active")

    objects = UserManager()

    USERNAME_FIELD = "username"
    REQUIRED_FIELDS = []

    def __str__(self):
        return self.username

    @property
    def organization_type(self) -> str | None:
        if self.organization:
            return self.organization.organization_type

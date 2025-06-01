from drf_lib.errors.exceptions import DomainException
from rest_framework import serializers
from src.apps.core.constants import OrganizationTypes
from src.apps.organization.models import Official


class OfficialSerializer(serializers.ModelSerializer):
    class Meta:
        model = Official
        fields = "__all__"
        required_fields = [
            "organization",
        ]

    def create(self, validated_data):
        validated_data["organization"] = self.context["request"].user.organization
        return Official.objects.create(**validated_data)


class OfficialListSerializer(serializers.ModelSerializer):
    class Meta:
        model = Official
        fields = ("id", "first_name", "middle_name", "last_name", "phone_number")
        read_only = True


class OfficialPatchSerializer(serializers.ModelSerializer):
    class Meta:
        model = Official
        exclude = ("organization",)

    def update(self, instance, validated_data):
        user = self.context["request"].user
        if (
            user.organization.organization_type
            != OrganizationTypes.CENTRAL_HEADQUARTERS
        ):
            if user.organization.id != instance.organization.id:
                raise DomainException(1001)

        return super().update(instance, validated_data)

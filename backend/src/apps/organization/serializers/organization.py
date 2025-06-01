# from drf_lib.errors.exceptions import DomainException
from rest_framework import serializers
from src.apps.dictionary.serializers.district import DistrictSerializer
from src.apps.dictionary.serializers.region import RegionSerializer
from src.apps.organization.models import Organization


class OrganizationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Organization
        fields = "__all__"
        read_only = True


class OrganizationDetailSerializer(serializers.ModelSerializer):
    region = RegionSerializer()
    district = DistrictSerializer()
    parent = OrganizationSerializer()

    class Meta:
        model = Organization
        fields = "__all__"
        read_only = True


class OrganizationPatchSerializer(serializers.ModelSerializer):
    class Meta:
        model = Organization
        fields = (
            "name_uz",
            "name_ru",
            "phone_number",
            "address",
        )

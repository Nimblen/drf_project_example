from rest_framework.serializers import ModelSerializer
from src.apps.dictionary.models import District
from src.apps.dictionary.serializers import RegionSerializer


class DistrictSerializer(ModelSerializer):
    region = RegionSerializer()

    class Meta:
        model = District
        fields = "__all__"

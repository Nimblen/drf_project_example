from django.http import Http404
from django_filters.rest_framework import DjangoFilterBackend
from drf_lib.errors.exceptions import DomainException
from rest_framework import viewsets
from rest_framework.filters import OrderingFilter
from rest_framework.response import Response
from src.apps.core.constants import APIGroupTypes, OrganizationTypes
from src.apps.core.permissions import ViewSetDynamicPermission
from src.apps.organization.filters import OrganizationFilter
from src.apps.organization.models import Organization
from src.apps.organization.serializers import (
    OrganizationDetailSerializer,
    OrganizationPatchSerializer,
    OrganizationSerializer,
)
from src.apps.organization.validators import get_organization_filter_args


class OrganizationViewSet(
    viewsets.GenericViewSet,
    viewsets.mixins.ListModelMixin,
    viewsets.mixins.RetrieveModelMixin,
    viewsets.mixins.UpdateModelMixin,
):
    queryset = Organization.objects.all()
    serializer_class = OrganizationSerializer
    permission_classes = [ViewSetDynamicPermission]
    filterset_class = OrganizationFilter
    filter_backends = [DjangoFilterBackend, OrderingFilter]
    ordering_fields = ["created_at", "updated_at"]
    ordering = ["-created_at"]

    start_name = "organization"

    def get_serializer_class(self):
        serializer = OrganizationSerializer
        if self.action == "retrieve":
            serializer = OrganizationDetailSerializer
        elif self.action in ["update", "partial_update"]:
            serializer = OrganizationPatchSerializer
        return serializer

    def get_queryset(self):
        if filter_args := get_organization_filter_args(self.request):
            return Organization.objects.filter(filter_args)
        else:
            return Organization.objects.none()

    def list(self, request, *args, **kwargs):
        """
        # Organization list

        ## Description
        This API lists all organization with the provided filter.

        ## Access

        ### ORGANIZATION_TYPES
        `CENTRAL_HEADQUARTERS`
        `REGIONAL_HEADQUARTERS`
        `DISTRICT_HEADQUARTERS`
        """
        return super().list(request, *args, **kwargs)

    def partial_update(self, request, *args, **kwargs):
        """
        # Organization partial_update

        ## Description
        This API updates existing organization with the provided payload. It returns the detailed information of the newly updated Organization.

        ## Access

        ### ORGANIZATION_TYPES
        `CENTRAL_HEADQUARTERS`
        `REGIONAL_HEADQUARTERS`
        `DISTRICT_HEADQUARTERS`

        """
        try:
            return super().partial_update(request, *args, **kwargs)
        except Http404:
            raise DomainException(
                1000, ctx={"class_name": Organization._meta.model_name}
            )

    def retrieve(self, request, *args, **kwargs):
        """
        # Organization retrieve

        ## Description
        This API returns detailed information of Organization with the provided id.

        ## Access

        ### ORGANIZATION_TYPES
        `CENTRAL_HEADQUARTERS`
        `REGIONAL_HEADQUARTERS`
        `DISTRICT_HEADQUARTERS`

        """
        try:
            user = self.get_object()
        except Http404:
            raise DomainException(
                1000, ctx={"class_name": Organization._meta.model_name}
            )
        serializer = self.get_serializer(user)
        return Response(serializer.data)


description = {
    "organization_list": {
        "organization_types": OrganizationTypes.ALL_ORGANIZATION_TYPES,
        "details": {
            "name_uz": "Tashkilot ro'yxatini ko'rish",
            "name_ru": "Просмотр списка организаций",
            "group_names": APIGroupTypes.ORGANIZATION,
        },
    },
    "organization_retrieve": {
        "organization_types": OrganizationTypes.ALL_ORGANIZATION_TYPES,
        "details": {
            "name_uz": "Tashkilot ma'lumotlarini olish",
            "name_ru": "Получение информации о организации",
            "group_names": APIGroupTypes.ORGANIZATION,
        },
    },
    "organization_update": {
        "organization_types": OrganizationTypes.ALL_ORGANIZATION_TYPES,
        "details": {
            "name_uz": "Tashkilot ma'lumotlarini o'zgartirish",
            "name_ru": "Изменение информации об организации",
            "group_names": APIGroupTypes.ORGANIZATION,
        },
    },
}

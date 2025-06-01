from django.http import Http404
from django_filters.rest_framework import DjangoFilterBackend
from drf_lib.errors.exceptions import DomainException
from rest_framework import status, viewsets
from rest_framework.filters import OrderingFilter
from rest_framework.response import Response
from src.apps.core.constants import APIGroupTypes, OrganizationTypes
from src.apps.core.permissions import ViewSetDynamicPermission
from src.apps.organization.filters import OfficialFilter
from src.apps.organization.models import Official
from src.apps.organization.serializers import (
    OfficialListSerializer,
    OfficialPatchSerializer,
    OfficialSerializer,
)
from src.apps.organization.validators import get_official_filter_args


class OfficialViewSet(viewsets.ModelViewSet):
    queryset = Official.objects.all()
    permission_classes = [ViewSetDynamicPermission]
    filterset_class = OfficialFilter
    filter_backends = [DjangoFilterBackend, OrderingFilter]
    ordering_fields = ["created_at", "updated_at"]
    ordering = ["-created_at"]
    serializer_class = OfficialListSerializer

    start_name = "official"

    def get_queryset(self):
        if filter_args := get_official_filter_args(self.request):
            return Official.objects.filter(filter_args)
        else:
            return Official.objects.none()

    def get_serializer_class(self):
        serializer = OfficialListSerializer
        if self.action == "create":
            serializer = OfficialSerializer
        elif self.action in ["update", "partial_update"]:
            serializer = OfficialPatchSerializer
        return serializer

    def create(self, request, *args, **kwargs):
        """
        # Official create

        ## Description
        This API creates new official with the provided payload. It returns the detailed information of the newly created official.

        ## Access

        ### ORGANIZATION_TYPES
        `CENTRAL_HEADQUARTERS`
        `REGIONAL_HEADQUARTERS`
        `DISTRICT_HEADQUARTERS`
        """

        return super().create(request, *args, **kwargs)

    def list(self, request, *args, **kwargs):
        """
        # Official list

        ## Description
        This API lists all Officials with the provided filter.

        ## Access

        ### ORGANIZATION_TYPES
        `CENTRAL_HEADQUARTERS`
        `REGIONAL_HEADQUARTERS`
        `DISTRICT_HEADQUARTERS`
        """
        return super().list(request, *args, **kwargs)

    def partial_update(self, request, *args, **kwargs):
        """
        # Official partial_update

        ## Description
        This API updates existing official with the provided payload. It returns the detailed information of the newly updated Official.

        ## Access

        ### ORGANIZATION_TYPES
        `CENTRAL_HEADQUARTERS`
        `REGIONAL_HEADQUARTERS`
        `DISTRICT_HEADQUARTERS`

        """
        try:
            return super().partial_update(request, *args, **kwargs)
        except Http404:
            raise DomainException(1000, ctx={"class_name": Official._meta.model_name})

    def retrieve(self, request, *args, **kwargs):
        """
        # Official retrieve

        ## Description
        This API returns detailed information of Official with the provided id.

        ## Access

        ### ORGANIZATION_TYPES
        `CENTRAL_HEADQUARTERS`
        `REGIONAL_HEADQUARTERS`
        `DISTRICT_HEADQUARTERS`

        """
        try:
            user = self.get_object()
        except Http404:
            raise DomainException(1000, ctx={"class_name": Official._meta.model_name})
        serializer = self.get_serializer(user)
        return Response(serializer.data)

    def destroy(self, request, *args, **kwargs):
        """
        # Official delete

        ## Description
        This API deletes official with the provided id.

        ## Access

        ### ORGANIZATION_TYPES
        `CENTRAL_HEADQUARTERS`
        `REGIONAL_HEADQUARTERS`
        `DISTRICT_HEADQUARTERS`

        """
        try:
            user = self.get_object()
        except Http404:
            raise DomainException(1000, ctx={"class_name": Official._meta.model_name})

        self.perform_destroy(user)
        return Response(status=status.HTTP_204_NO_CONTENT)


description = {
    "official_list": {
        "organization_types": OrganizationTypes.ALL_ORGANIZATION_TYPES,
        "details": {
            "name_uz": "Xodimlarni ro'yxatini ko'rish",
            "name_ru": "Просмотр списка сотрудников",
            "group_names": APIGroupTypes.ORGANIZATION,
        },
    },
    "official_create": {
        "organization_types": OrganizationTypes.ALL_ORGANIZATION_TYPES,
        "details": {
            "name_uz": "Xodim yaratish",
            "name_ru": "Создание сотрудника",
            "group_names": APIGroupTypes.ORGANIZATION,
        },
    },
    "official_retrieve": {
        "organization_types": OrganizationTypes.ALL_ORGANIZATION_TYPES,
        "details": {
            "name_uz": "Xodim ma'lumotlarini olish",
            "name_ru": "Просмотр информации о сотруднике",
            "group_names": APIGroupTypes.ORGANIZATION,
        },
    },
    "official_update": {
        "organization_types": OrganizationTypes.ALL_ORGANIZATION_TYPES,
        "details": {
            "name_uz": "Xodim ma'lumotlarini o'zgartirish",
            "name_ru": "Изменение информации о сотруднике",
            "group_names": APIGroupTypes.ORGANIZATION,
        },
    },
    "official_destroy": {
        "organization_types": OrganizationTypes.ALL_ORGANIZATION_TYPES,
        "details": {
            "name_uz": "Xodimni o'chirish",
            "name_ru": "Удаление сотрудника",
            "group_names": APIGroupTypes.ORGANIZATION,
        },
    },
}

from django.contrib.auth import authenticate
from django.http import Http404
from django_filters.rest_framework import DjangoFilterBackend
from drf_lib.errors.exceptions import DomainException
from rest_framework import status, viewsets
from rest_framework.decorators import action
from rest_framework.filters import OrderingFilter
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from rest_framework_simplejwt.tokens import RefreshToken
from src.apps.core.constants import APIGroupTypes, OrganizationTypes
from src.apps.core.permissions import ViewSetDynamicPermission
from src.apps.user.filters import UserFilter
from src.apps.user.models import User
from src.apps.user.serializers import (
    UserDetailSerializer,
    UserLoginSerializer,
    UserPatchSerializer,
    UserSerializer,
)
from src.apps.user.validators import get_user_filter_args, validate_deletion


class UserViewSet(viewsets.ModelViewSet):
    queryset = User.objects.filter(is_staff=False, is_superuser=False)
    permission_classes = [ViewSetDynamicPermission]
    filterset_class = UserFilter
    filter_backends = [DjangoFilterBackend, OrderingFilter]
    ordering_fields = ["created_at", "updated_at"]
    ordering = ["-created_at"]
    serializer_class = UserPatchSerializer

    start_name = "user"
    custom_actions = ["login", "get_me"]

    def get_queryset(self):
        if getattr(self, "swagger_fake_view", False):
            return User.objects.none()

        if filter_args := get_user_filter_args(self.request, self.action):
            if self.action in ["retrieve", "get_me"]:
                return (
                    User.objects.filter(filter_args)
                    .select_related(
                        "organization",
                    )
                    .prefetch_related("role__actions")
                )
            return User.objects.filter(filter_args)
        else:
            return User.objects.none()

    def get_serializer_class(self):
        serializer_class = UserPatchSerializer
        if self.action == "login":
            serializer_class = UserLoginSerializer
        elif self.action in ["retrieve", "get_me", "list"]:
            serializer_class = UserDetailSerializer
        elif self.action == "create":
            serializer_class = UserSerializer
        return serializer_class

    @action(
        detail=False,
        methods=["post"],
        permission_classes=[AllowAny],
    )
    def login(self, request):
        """
        # User login

        ## Description
        This endpoint authenticates the user based on the **credentials(username and password)**. The response provides access and refresh tokens.

        ## Access
        `Any`
        """

        serializer = UserLoginSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        username = serializer.validated_data.get("username")
        password = serializer.validated_data.get("password")

        user = authenticate(username=username, password=password)

        if user is None:
            raise DomainException(2000)

        refresh = RefreshToken.for_user(user)
        token_data = {
            "refresh": str(refresh),
            "access": str(refresh.access_token),
        }
        return Response(token_data, status=status.HTTP_200_OK)

    @action(
        detail=False, methods=["get"], permission_classes=[ViewSetDynamicPermission]
    )
    def get_me(self, request):
        """
        # User me

        ## Description
        This endpoint returns information of the user that requested this api.

        ## Access

        ### ORGANIZATION_TYPES
        `CENTRAL_HEADQUARTERS`
        `REGIONAL_HEADQUARTERS`
        `DISTRICT_HEADQUARTERS`

        """
        serializer = self.get_serializer(request.user)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def create(self, request, *args, **kwargs):
        """
        # User create

        ## Description
        This API creates new user with the provided payload. It returns the detailed information of the newly created user.

        ## Access

        ### ORGANIZATION_TYPES
        `CENTRAL_HEADQUARTERS`
        `REGIONAL_HEADQUARTERS`
        `DISTRICT_HEADQUARTERS`
        """

        return super().create(request, *args, **kwargs)

    def list(self, request, *args, **kwargs):
        """
        # User list

        ## Description
        This API lists all users with the provided filter.

        ## Access

        ### ORGANIZATION_TYPES
        `CENTRAL_HEADQUARTERS`
        `REGIONAL_HEADQUARTERS`
        `DISTRICT_HEADQUARTERS`
        """
        return super().list(request, *args, **kwargs)

    def partial_update(self, request, *args, **kwargs):
        """
        # User partial_update

        ## Description
        This API updates existing user with the provided payload. It returns the detailed information of the newly updated user.

        ## Access

        ### ORGANIZATION_TYPES
        `CENTRAL_HEADQUARTERS`
        `REGIONAL_HEADQUARTERS`
        `DISTRICT_HEADQUARTERS`

        """
        try:
            return super().partial_update(request, *args, **kwargs)
        except Http404:
            raise DomainException(1000, ctx={"class_name": User._meta.model_name})

    def retrieve(self, request, *args, **kwargs):
        """
        # User retrieve

        ## Description
        This API returns detailed information of user with the provided id.

        ## Access

        ### ORGANIZATION_TYPES
        `CENTRAL_HEADQUARTERS`
        `REGIONAL_HEADQUARTERS`
        `DISTRICT_HEADQUARTERS`

        """
        try:
            user = self.get_object()
        except Http404:
            raise DomainException(1000, ctx={"class_name": User._meta.model_name})
        serializer = self.get_serializer(user)
        return Response(serializer.data)

    def destroy(self, request, *args, **kwargs):
        """
        # User delete

        ## Description
        This API deletes user with the provided id.

        ## Access

        ### ORGANIZATION_TYPES
        `CENTRAL_HEADQUARTERS`
        `REGIONAL_HEADQUARTERS`
        `DISTRICT_HEADQUARTERS`

        """
        try:
            user = self.get_object()
        except Http404:
            raise DomainException(1000, ctx={"class_name": User._meta.model_name})

        validate_deletion(user, request.user)
        self.perform_destroy(user)
        return Response(status=status.HTTP_204_NO_CONTENT)


description = {
    "user_login": {
        "organization_types": OrganizationTypes.ALL_ORGANIZATION_TYPES,
        "details": {
            "name_uz": "Tizimga kirish",
            "name_ru": "Авторизация",
            "group_names": APIGroupTypes.USER,
        },
    },
    "user_list": {
        "organization_types": OrganizationTypes.ALL_ORGANIZATION_TYPES,
        "details": {
            "name_uz": "Foydalanuvchilar ro'yxatini ko'rish",
            "name_ru": "Просмотр список пользователей",
            "group_names": APIGroupTypes.USER,
        },
    },
    "user_create": {
        "organization_types": OrganizationTypes.ALL_ORGANIZATION_TYPES,
        "details": {
            "name_uz": "Foydalanuvchilar yaratish",
            "name_ru": "Создание пользователей",
            "group_names": APIGroupTypes.USER,
        },
    },
    "user_retrieve": {
        "organization_types": OrganizationTypes.ALL_ORGANIZATION_TYPES,
        "details": {
            "name_uz": "Foydalanuvchi ma'lumotlarini olish",
            "name_ru": "Получение данных о пользователе",
            "group_names": APIGroupTypes.USER,
        },
    },
    "user_update": {
        "organization_types": OrganizationTypes.ALL_ORGANIZATION_TYPES,
        "details": {
            "name_uz": "Foydalanuvchi ma'lumotlarini o'zgartirish",
            "name_ru": "Изменение информации о пользователе",
            "group_names": APIGroupTypes.USER,
        },
    },
    "user_destroy": {
        "organization_types": [
            OrganizationTypes.CENTRAL_HEADQUARTERS,
            OrganizationTypes.REGIONAL_HEADQUARTERS,
        ],
        "details": {
            "name_uz": "Foydalanuvchini o'chirish",
            "name_ru": "Удаление пользователя",
            "group_names": APIGroupTypes.USER,
        },
    },
    "user_get_me": {
        "organization_types": OrganizationTypes.ALL_ORGANIZATION_TYPES,
        "details": {
            "name_uz": "Foydalanuvchining o'z ma'lumotlarini ko'rishi",
            "name_ru": "Просмотр своих данных пользователем",
            "group_names": APIGroupTypes.USER,
        },
    },
}

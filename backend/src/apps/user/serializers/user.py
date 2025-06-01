from rest_framework import serializers
from src.apps.organization.models import Organization
from src.apps.organization.serializers import OrganizationSerializer
from src.apps.user.models import User
from src.apps.user.serializers.role import RoleSerializer
from src.apps.user.validators import validate_user_data
from src.apps.user.validators.user import validate_passwords, validate_username


class UserSerializer(serializers.ModelSerializer):
    username = serializers.CharField(max_length=100, help_text="username of user")
    password = serializers.CharField(write_only=True, help_text="user's password")
    password_2 = serializers.CharField(
        write_only=True, help_text="password verification"
    )
    organization = serializers.PrimaryKeyRelatedField(
        help_text="organization of user",
        queryset=Organization.objects.all(),
    )

    class Meta:
        model = User
        fields = (
            "id",
            "username",
            "password",
            "password_2",
            "organization",
            "role",
        )
        read_only_fields = ("id",)
        write_only_fields = (
            "password",
            "password_2",
        )

    def create(self, validated_data):
        request = self.context.get("request")
        user_data = validate_user_data(request, validated_data)
        user = User.objects.create(**user_data)
        user.set_password(validated_data.get("password"))
        user.save()
        return user


class UserPatchSerializer(UserSerializer):
    class Meta:
        model = User
        fields = (
            "id",
            "username",
            "password",
            "password_2",
        )
        read_only_fields = ("id",)
        write_only_fields = (
            "password",
            "password_2",
        )

    def update(self, instance, validated_data):
        username = validated_data.get("username")
        password_1 = validated_data.get("password")
        password_2 = validated_data.get("password_2")
        update_data = {}
        if username:
            validate_username(username)
            update_data["username"] = username

        if password_1 and password_2:
            validate_passwords(password_1, password_2)
            instance.set_password(password_1)
            instance.save()

        return super().update(instance, update_data)


class UserDetailSerializer(serializers.ModelSerializer):
    role = RoleSerializer(required=False)
    organization = OrganizationSerializer(required=False)

    class Meta:
        model = User
        fields = (
            "id",
            "username",
            "role",
            "organization",
            "organization_type",
        )
        read_only = True


class UserLoginSerializer(serializers.Serializer):
    username = serializers.CharField(required=True, help_text="username of user")
    password = serializers.CharField(required=True, help_text="password")


class LoginResponseSerializer(serializers.Serializer):
    access = serializers.CharField()
    refresh = serializers.CharField()

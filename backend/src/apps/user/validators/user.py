from django.db.models import Q
from drf_lib.errors.exceptions import DomainException
from src.apps.core.constants import OrganizationTypes
from src.apps.user.models import Role, User


def validate_user_data(request, validated_data):
    username = validated_data.get("username")
    password_1 = validated_data.get("password")
    password_2 = validated_data.get("password_2")
    organization_type = validated_data.get("organization").organization_type
    role = Role.objects.filter(organization_type=organization_type).first()
    user_data = {}

    user_data["username"] = username

    validate_passwords(password_1, password_2)
    validate_username(username)
    validate_user_creation_hierarchy(request, organization_type)
    validate_user_role(user_data, role, organization_type)
    validate_user_organization(request, validated_data.get("organization"), user_data)
    return user_data


def validate_passwords(password_1, password_2):
    if password_1 != password_2:
        raise DomainException(2005)


def validate_user_organization(request, organization, user_data):
    user_organization_type = request.user.organization_type
    if user_organization_type == OrganizationTypes.REGIONAL_HEADQUARTERS:
        if organization.region_id != request.user.organization.region_id:
            raise DomainException(2007)
    if user_organization_type == OrganizationTypes.DISTRICT_HEADQUARTERS:
        if organization.id != request.user.organization.id:
            raise DomainException(2007)

    user_data["organization"] = organization
    return user_data


def validate_username(username):
    if User.objects.filter(username=username).exists():
        raise DomainException(2006)


def validate_user_role(user_data, role, organization_type):
    if role.organization_type != organization_type:
        raise DomainException(2004)

    user_data["role"] = role
    return user_data


def validate_user_creation_hierarchy(request, organization_type):
    user_creation_hieararchy_data = {
        OrganizationTypes.CENTRAL_HEADQUARTERS: [
            OrganizationTypes.REGIONAL_HEADQUARTERS,
            OrganizationTypes.DISTRICT_HEADQUARTERS,
        ],
        OrganizationTypes.REGIONAL_HEADQUARTERS: [
            OrganizationTypes.REGIONAL_HEADQUARTERS,
            OrganizationTypes.DISTRICT_HEADQUARTERS,
        ],
        OrganizationTypes.DISTRICT_HEADQUARTERS: [
            OrganizationTypes.DISTRICT_HEADQUARTERS,
        ],
    }
    user_organization_type = request.user.organization_type
    if not user_organization_type == OrganizationTypes.CENTRAL_HEADQUARTERS:
        valid_organization_types_for_creation = user_creation_hieararchy_data.get(
            user_organization_type, []
        )

        if organization_type not in valid_organization_types_for_creation:
            raise DomainException(2003)


def validate_user_organization_region_district(request, organization):
    request_user_org_type = request.user.organization_type
    condition = False
    if request_user_org_type == OrganizationTypes.CENTRAL_HEADQUARTERS:
        condition = True
    if request_user_org_type == OrganizationTypes.REGIONAL_HEADQUARTERS:
        condition = organization.region_id == request.user.organization.region_id
    if request_user_org_type == OrganizationTypes.DISTRICT_HEADQUARTERS:
        condition = organization.district_id == request.user.organization.district_id

    if not condition:
        raise DomainException(2007)

    return organization


def get_user_filter_args(request, action_name):
    filter_args = None
    if request.user.organization_type == OrganizationTypes.CENTRAL_HEADQUARTERS:
        filter_args = Q(
            organization__organization_type__in=[
                OrganizationTypes.CENTRAL_HEADQUARTERS,
                OrganizationTypes.REGIONAL_HEADQUARTERS,
                OrganizationTypes.DISTRICT_HEADQUARTERS,
            ]
        )
    if request.user.organization_type == OrganizationTypes.REGIONAL_HEADQUARTERS:
        filter_args = Q(
            organization__organization_type__in=[
                OrganizationTypes.REGIONAL_HEADQUARTERS,
                OrganizationTypes.DISTRICT_HEADQUARTERS,
            ],
            organization__region_id=request.user.organization.region_id,
        )

    if request.user.organization_type == OrganizationTypes.DISTRICT_HEADQUARTERS:
        filter_args = Q(
            organization_id=request.user.organization_id,
        )

    if filter_args:
        if action_name not in ["partial_update", "update"]:
            filter_args &= ~Q(id=request.user.id)
    return filter_args


def validate_deletion(user, requested_user):
    if requested_user.organization_type == OrganizationTypes.CENTRAL_HEADQUARTERS:
        if user.id == requested_user.id:
            raise DomainException(2001)
    elif requested_user.organization_type == OrganizationTypes.REGIONAL_HEADQUARTERS:
        if user.id == requested_user.id:
            raise DomainException(2001)

        if user.organization.region_id != requested_user.organization.region_id:
            raise DomainException(2002)
    elif requested_user.organization_type == OrganizationTypes.DISTRICT_HEADQUARTERS:
        raise DomainException(1001)

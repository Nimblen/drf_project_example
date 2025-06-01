
class OrganizationTypes:
    CENTRAL_HEADQUARTERS = "CHQ"
    REGIONAL_HEADQUARTERS = "RHQ"
    DISTRICT_HEADQUARTERS = "DHQ"

    ORGANIZATION_TYPE_CHOICES = [
        (CENTRAL_HEADQUARTERS, "CENTRAL HEADQUARTERS"),
        (REGIONAL_HEADQUARTERS, "REGIONAL HEADQUARTERS"),
        (DISTRICT_HEADQUARTERS, "DISTRICT HEADQUARTERS"),
    ]

    ALL_ORGANIZATION_TYPES = [
        organization_type
        for organization_type, organization_type_detail in ORGANIZATION_TYPE_CHOICES
    ]


class IconTypes:
    ERROR = "error"
    WARNING = "warning"
    INFO = "info"


class ErrorTypes:
    VALIDATION_ERROR = "validation_error"
    SERVER_ERROR = "server_error"
    DOMAIN_ERROR = "domain_error"


class ErrorLanguageTypes:
    UZ = "uz"
    RU = "ru"


class APIGroupTypes:
    CORE = "core"
    USER = "user"
    ORGANIZATION = "organization"
    DICTIONARY = "dictionary"


from drf_lib.errors.exceptions import DomainException


class ConstraintNames:
    def __init__(self, exc, constraint_name):
        self.exc = exc
        self.constraint_name = constraint_name

    # PARLIAMENTARY
    UNIQUE_CENTRAL_HEADQUARTERS_FOR_ORGANIZATIONS = (
        "unique_central_headquarters_for_organizations"
    )
    UNIQUE_REGIONAL_HEADQUARTERS_FOR_ORGANIZATIONS = (
        "unique_regional_headquarters_for_organizations"
    )
    UNIQUE_DISTRICT_HEADQUARTERS_FOR_ORGANIZATIONS = (
        "unique_district_headquarters_for_organizations"
    )

    CONSTRAINT_EXCEPTIONS = {
        # Organization
        UNIQUE_CENTRAL_HEADQUARTERS_FOR_ORGANIZATIONS: DomainException(4000),
        UNIQUE_REGIONAL_HEADQUARTERS_FOR_ORGANIZATIONS: DomainException(4000),
        UNIQUE_DISTRICT_HEADQUARTERS_FOR_ORGANIZATIONS: DomainException(4000),
    }

    def get_exception_class(self):
        for constraint, exception in self.CONSTRAINT_EXCEPTIONS.items():
            if self.constraint_name and self.constraint_name in constraint:
                return exception


class GenderChoices:
    MALE = "M"
    FEMALE = "F"

    GENDER_CHOICES = [
        (MALE, "Male"),
        (FEMALE, "Female"),
    ]


class OrganizationRoleNames:
    CHQ_ROLE_NAME = "Markaziy Shtab"
    RHQ_ROLE_NAME = "Hududiy Shtab"
    DHQ_ROLE_NAME = "Tuman Shtab"


class ReasonType:
    ALLOCATE = "AL"
    REJECT = "RD"
    CHOICES = (
        (ALLOCATE, "To allocate"),
        (REJECT, "To reject"),
    )


class AllocationRequestStatuses:
    NEW = "NW"
    APPROVED = "AD"
    CONFIRMED = "CD"
    REJECTED = "RD"
    STATUS_CHOICES = (
        (NEW, "New"),
        (APPROVED, "Approved"),
        (CONFIRMED, "Confirmed"),
        (REJECTED, "Rejected"),
    )


class AllocationRequestLevels:
    CENTRAL = "CL"
    REGIONAL = "RL"
    DISTRICT = "DT"
    LEVEL_CHOICES = (
        (CENTRAL, "Central level"),
        (REGIONAL, "Regional level"),
        (DISTRICT, "District level"),
    )


class AllocationRequestCreatorTypes:
    POLLING_STATION_USER = "PU"
    CALL_CENTER_USER = "CU"
    CHOICES = (
        (POLLING_STATION_USER, "Polling station user"),
        (CALL_CENTER_USER, "Call center user"),
    )


# Error response example
# [
#     {
#         "key": "age",
#         "code": 1004,
#         "show": False,
#         "icon_type": None,  # error, warning, info
#         "type": "validation_error",  # server_error, domain_error
#         "messages": ["Обязательное поле."],
#     }
# ]

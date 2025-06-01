ERROR_START_NUMBERS = {
    1: "core",
    2: "user",
    3: "dictionary",
    4: "organization",
    5: "allocation",
    7: "services",
    6: "statistic",
}

from .core import ERRORS as CORE_ERRORS
from .organization import ERRORS as ORGANIZATION_ERRORS
from .user import ERRORS as USER_ERRORS

ERRORS = dict()

ERRORS.update(CORE_ERRORS)
ERRORS.update(USER_ERRORS)
ERRORS.update(ORGANIZATION_ERRORS)

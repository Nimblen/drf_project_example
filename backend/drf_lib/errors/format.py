from copy import deepcopy

from src.apps.core.constants import ErrorLanguageTypes, ErrorTypes, IconTypes
from src.errors import ERRORS


def get_error_message(code, lang_code, ctx=None) -> tuple:
    messages = ERRORS.get(code)
    message = messages.get(lang_code)
    if ctx:
        message = message.format(**ctx)
    return message, messages.get("status_code")


def format_error_response(
    error_data={},
    exception_instance=None,
    icon_type=IconTypes.ERROR,
    error_type=ErrorTypes.VALIDATION_ERROR,
    lang_code=ErrorLanguageTypes.RU,
) -> tuple:
    error_response = list()
    status_code = 500
    error_template = {
        "key": None,
        "code": None,
        "show": True,
        "icon_type": icon_type,  # error, warning, info
        "type": error_type,  # server_error, domain_error, validation_error
        "messages": list(),
    }

    if error_type == ErrorTypes.VALIDATION_ERROR:
        status_code = 400
        for key, messages in error_data.items():
            error_template = deepcopy(error_template)
            details = {
                "key": key,
                "messages": messages,
            }
            error_template.update(details)
            error_response.append(error_template)

    elif error_type == ErrorTypes.DOMAIN_ERROR:
        error_code = exception_instance.code
        error_ctx = exception_instance.ctx
        error_lang_code = (
            exception_instance.lang_code if exception_instance.lang_code else lang_code
        )
        show_error = exception_instance.show
        error_icon_type = exception_instance.icon_type
        error_message, error_status_code = get_error_message(
            error_code, error_lang_code, ctx=error_ctx
        )
        status_code = error_status_code

        error_template["code"] = error_code
        error_template["messages"] = [error_message]
        error_template["show"] = show_error
        error_template["icon_type"] = error_icon_type

        error_response.append(error_template)
    elif error_type == ErrorTypes.SERVER_ERROR:
        error_template["messages"].append(str(exception_instance))
        return error_template, status_code

    return error_response, status_code
    
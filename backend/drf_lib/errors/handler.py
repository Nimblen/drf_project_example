from django.core.exceptions import PermissionDenied as DjangoPermissionDenied
from django.db.models.deletion import ProtectedError
from django.db.utils import DatabaseError
from django.http import Http404
from rest_framework.exceptions import (
    APIException,
    AuthenticationFailed,
    NotAuthenticated,
)
from rest_framework.exceptions import PermissionDenied as DRFPermissionDenied
from rest_framework.response import Response
from rest_framework.views import exception_handler
from src.apps.core.constants import ConstraintNames, ErrorLanguageTypes, ErrorTypes

from .exceptions import DomainException
from .format import format_error_response


def custom_exception_handler(exc, context):
    response = exception_handler(exc, context)
    lang_code = ErrorLanguageTypes.RU
    if request := context.get("request", None):
        # get from accept-language header
        lang_code = request.headers.get("Accept-Language", ErrorLanguageTypes.RU)

    if isinstance(exc, (DjangoPermissionDenied, DRFPermissionDenied)):
        exc = DomainException(1001)
        error_response, status_code = format_error_response(
            exception_instance=exc,
            error_type=ErrorTypes.DOMAIN_ERROR,
            lang_code=lang_code,
        )
        return Response(error_response, status=status_code)

    if isinstance(exc, DatabaseError):
        cause = exc.__cause__
        constraint_name = None
        if hasattr(cause, "diag") and hasattr(cause.diag, "constraint_name"):
            constraint_name = cause.diag.constraint_name
        constraints = ConstraintNames(exc, constraint_name)
        constraint_exception = constraints.get_exception_class()
        if constraint_exception:
            error_response, status_code = format_error_response(
                exception_instance=constraint_exception,
                error_type=ErrorTypes.DOMAIN_ERROR,
                lang_code=lang_code,
            )
            return Response(error_response, status=status_code)

    if isinstance(exc, DomainException):
        error_response, status_code = format_error_response(
            exception_instance=exc,
            error_type=ErrorTypes.DOMAIN_ERROR,
            lang_code=lang_code,
        )
        return Response(error_response, status=status_code)

    if isinstance(exc, (AuthenticationFailed, NotAuthenticated)):
        exc = DomainException(2010)
        error_response, status_code = format_error_response(
            exception_instance=exc,
            error_type=ErrorTypes.DOMAIN_ERROR,
            lang_code=lang_code,
        )
        return Response(error_response, status=status_code)

    if isinstance(exc, Http404):
        error_response, status_code = format_error_response(
            response.data, lang_code=lang_code
        )
        return Response(error_response, status=404)

    if isinstance(exc, ProtectedError):
        exc = DomainException(1003)
        error_response, status_code = format_error_response(
            exception_instance=exc,
            error_type=ErrorTypes.DOMAIN_ERROR,
            lang_code=lang_code,
        )
        return Response(error_response, status=status_code)

    if isinstance(exc, APIException):
        error_response, status_code = format_error_response(
            response.data, lang_code=lang_code
        )
        return Response(error_response, status=status_code)

    if response is None:
        return response

    return response

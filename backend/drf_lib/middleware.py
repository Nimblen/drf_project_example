from django.http import JsonResponse
from src.apps.core.constants import ErrorTypes

from .errors.format import format_error_response


class ProcessExceptions:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        return self.get_response(request)

    def process_exception(self, request, exception):
        
        formatted_response, status_code = format_error_response(
            exception_instance=exception, error_type=ErrorTypes.SERVER_ERROR
        )
        return JsonResponse(formatted_response, status=status_code)

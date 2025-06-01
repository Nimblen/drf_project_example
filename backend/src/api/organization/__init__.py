from django.urls import include, path
from rest_framework import routers

from .official import OfficialViewSet
from .organization import OrganizationViewSet

router = routers.DefaultRouter()
router.register(r"official", OfficialViewSet)
router.register(r"organization", OrganizationViewSet)

urlpatterns = [path("", include(router.urls))]

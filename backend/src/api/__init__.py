from . import organization, user

urlpatterns = user.urlpatterns + organization.urlpatterns

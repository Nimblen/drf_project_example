import uuid

import factory
from src.apps.user.models import User
from tests.fake import fake


class UserFactory(factory.django.DjangoModelFactory):
    class Meta:
        model = User

    username = factory.LazyFunction(lambda: str(uuid.uuid4()))
    password = fake.password()

import random
import string

import factory
from src.apps.organization.models import Official


def generate_uzbekistan_phone():
    # Uzbekistan country code
    country_code = "+998"

    # Uzbekistan mobile operator codes
    operator_codes = ["90", "91", "93", "94", "95", "97", "98", "99", "33", "88"]

    # Choose a random operator code
    operator = random.choice(operator_codes)

    # Generate 7 random digits for the rest of the number
    subscriber_number = "".join(random.choices("0123456789", k=7))

    # Combine all parts
    phone_number = f"{country_code}{operator}{subscriber_number}"

    return phone_number


def generate_passport_serial():
    # Generate 2 random uppercase letters
    letters = "".join(random.choices(string.ascii_uppercase, k=2))
    # Generate 7 random digits
    digits = "".join(random.choices(string.digits, k=7))
    return f"{letters}{digits}"


class OfficialFactory(factory.django.DjangoModelFactory):
    class Meta:
        model = Official

    first_name = factory.Faker("first_name")
    middle_name = factory.Faker("first_name")
    last_name = factory.Faker("last_name")
    phone_number = factory.LazyFunction(generate_uzbekistan_phone)
    place_of_work = factory.Faker("company")
    passport_serial = factory.LazyFunction(generate_passport_serial)
    organization = factory.SubFactory(
        "tests.factories.organization.organization.OrganizationFactory"
    )

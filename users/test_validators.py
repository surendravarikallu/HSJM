from django.test import SimpleTestCase
from django.core.exceptions import ValidationError
from .domain_validators import validate_university_email

class ValidatorTests(SimpleTestCase):
    def test_valid_emails(self):
        try:
            validate_university_email("student@kits.edu")
        except ValidationError:
            self.fail("validate_university_email raised ValidationError unexpectedly!")

    def test_invalid_emails(self):
        with self.assertRaises(ValidationError):
            validate_university_email("student@gmail.com")

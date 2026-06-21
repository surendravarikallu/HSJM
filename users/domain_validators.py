from django.core.exceptions import ValidationError

ALLOWED_DOMAINS = ['.edu', 'college.in', 'university.ac.in', 'kits.edu']

def validate_university_email(value):
    email = value.lower()
    valid = any(email.endswith(domain) for domain in ALLOWED_DOMAINS)
    if not valid:
        raise ValidationError('Email must belong to a verified university domain.')

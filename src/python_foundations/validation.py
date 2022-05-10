"""Input validation and exception-handling exercises."""

import re


class ValidationError(ValueError):
    def __init__(self, errors):
        self.errors = list(errors)
        super().__init__("; ".join(self.errors))


def require_text(value, field_name):
    if value is None or not str(value).strip():
        raise ValidationError([f"{field_name} is required"])
    return str(value).strip()


def parse_positive_int(value, field_name="value"):
    try:
        number = int(value)
    except (TypeError, ValueError) as exc:
        raise ValidationError([f"{field_name} must be an integer"]) from exc
    if number <= 0:
        raise ValidationError([f"{field_name} must be positive"])
    return number


def validate_registration(record):
    errors = []
    name = str(record.get("name", "")).strip()
    email = str(record.get("email", "")).strip().lower()
    age = record.get("age")

    if not name:
        errors.append("name is required")
    if not re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", email):
        errors.append("email is invalid")
    try:
        age = int(age)
        if age < 13:
            errors.append("age must be at least 13")
    except (TypeError, ValueError):
        errors.append("age must be an integer")

    if errors:
        raise ValidationError(errors)
    return {"name": name, "email": email, "age": age}


def first_valid(values, converter):
    last_error = None
    for value in values:
        try:
            return converter(value)
        except (TypeError, ValueError) as exc:
            last_error = exc
    if last_error is None:
        raise ValueError("no values were provided")
    raise ValueError("none of the values could be converted") from last_error

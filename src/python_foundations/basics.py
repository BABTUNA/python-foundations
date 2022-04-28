"""Exercises covering values, built-in types, and operators."""

from decimal import Decimal, ROUND_HALF_UP


def celsius_to_fahrenheit(celsius):
    return celsius * 9 / 5 + 32


def split_duration(total_seconds):
    if total_seconds < 0:
        raise ValueError("total_seconds cannot be negative")
    minutes, seconds = divmod(total_seconds, 60)
    return minutes, seconds


def calculate_tip(subtotal, percent):
    subtotal = Decimal(str(subtotal))
    percent = Decimal(str(percent))
    if subtotal < 0 or percent < 0:
        raise ValueError("subtotal and percent cannot be negative")
    tip = subtotal * percent / Decimal("100")
    return tip.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)


def format_profile(name, age, active=True):
    status = "active" if active else "inactive"
    return f"{name.strip()} is {int(age)} years old ({status})"


def parse_boolean(value):
    normalized = str(value).strip().lower()
    if normalized in {"true", "yes", "1", "on"}:
        return True
    if normalized in {"false", "no", "0", "off"}:
        return False
    raise ValueError(f"cannot convert {value!r} to bool")


def percentage(part, whole):
    if whole == 0:
        raise ValueError("whole cannot be zero")
    return part / whole * 100

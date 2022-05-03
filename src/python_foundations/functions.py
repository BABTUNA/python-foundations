"""Examples of functions, arguments, scope, and module imports."""

from statistics import mean

from python_foundations.text_utils import slugify


def greet(name, greeting="Hello", *, punctuation="!"):
    return f"{greeting}, {name.strip()}{punctuation}"


def summarize_scores(*scores):
    if not scores:
        return {"count": 0, "minimum": None, "maximum": None, "average": None}
    return {
        "count": len(scores),
        "minimum": min(scores),
        "maximum": max(scores),
        "average": mean(scores),
    }


def format_record(name, **fields):
    parts = [f"name={name}"]
    parts.extend(f"{key}={value}" for key, value in sorted(fields.items()))
    return ", ".join(parts)


def make_counter(start=0):
    count = start

    def increment(step=1):
        nonlocal count
        count += step
        return count

    return increment


def apply_discount(price, discount_function):
    discounted = discount_function(price)
    if discounted < 0:
        raise ValueError("discounted price cannot be negative")
    return discounted


def lesson_filename(title):
    return f"{slugify(title)}.md"

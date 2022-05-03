"""Small text helpers used by the functions module."""

import re


def slugify(text):
    text = text.strip().lower()
    text = re.sub(r"[^a-z0-9]+", "-", text)
    return text.strip("-")


def title_case_words(words):
    return " ".join(word.capitalize() for word in words)

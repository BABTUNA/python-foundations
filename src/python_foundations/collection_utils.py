"""Exercises for lists, tuples, dictionaries, sets, and comprehensions."""


def unique_in_order(values):
    seen = set()
    result = []
    for value in values:
        if value not in seen:
            seen.add(value)
            result.append(value)
    return result


def group_by_initial(names):
    groups = {}
    for name in sorted(names, key=str.lower):
        cleaned = name.strip()
        if not cleaned:
            continue
        initial = cleaned[0].upper()
        groups.setdefault(initial, []).append(cleaned)
    return groups


def word_counts(words):
    counts = {}
    for word in words:
        normalized = word.strip().lower()
        if normalized:
            counts[normalized] = counts.get(normalized, 0) + 1
    return counts


def passing_scores(scores, minimum=60):
    return [score for score in scores if score >= minimum]


def invert_mapping(mapping):
    inverted = {}
    for key, value in mapping.items():
        inverted.setdefault(value, []).append(key)
    return inverted


def sort_records(records, field, reverse=False):
    return sorted(records, key=lambda record: record[field], reverse=reverse)


def coordinate_grid(width, height):
    return [(x, y) for y in range(height) for x in range(width)]


def common_values(left, right):
    return set(left) & set(right)

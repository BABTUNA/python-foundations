"""Iterator protocol and generator exercises."""

from itertools import islice


class Countdown:
    def __init__(self, start):
        if start < 0:
            raise ValueError("start cannot be negative")
        self.current = start

    def __iter__(self):
        return self

    def __next__(self):
        if self.current < 0:
            raise StopIteration
        value = self.current
        self.current -= 1
        return value


def read_nonblank_lines(path):
    with open(path, encoding="utf-8") as text_file:
        for line in text_file:
            cleaned = line.strip()
            if cleaned:
                yield cleaned


def running_totals(values):
    total = 0
    for value in values:
        total += value
        yield total


def batched(iterable, size):
    if size <= 0:
        raise ValueError("size must be positive")
    iterator = iter(iterable)
    while True:
        batch = tuple(islice(iterator, size))
        if not batch:
            return
        yield batch


def take(iterable, count):
    if count < 0:
        raise ValueError("count cannot be negative")
    return list(islice(iterable, count))


def transform_pipeline(values, *functions):
    for value in values:
        result = value
        for function in functions:
            result = function(result)
        yield result

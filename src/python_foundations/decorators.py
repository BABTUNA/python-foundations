"""Decorators and context-manager exercises."""

import time
from contextlib import contextmanager
from functools import wraps


def count_calls(function):
    @wraps(function)
    def wrapper(*args, **kwargs):
        wrapper.calls += 1
        return function(*args, **kwargs)

    wrapper.calls = 0
    return wrapper


def retry(attempts=3, exceptions=(Exception,), delay=0):
    if attempts < 1:
        raise ValueError("attempts must be at least 1")

    def decorate(function):
        @wraps(function)
        def wrapper(*args, **kwargs):
            last_error = None
            for attempt in range(attempts):
                try:
                    return function(*args, **kwargs)
                except exceptions as exc:
                    last_error = exc
                    if delay and attempt < attempts - 1:
                        time.sleep(delay)
            raise last_error

        return wrapper

    return decorate


def timed(function):
    @wraps(function)
    def wrapper(*args, **kwargs):
        started = time.perf_counter()
        result = function(*args, **kwargs)
        elapsed = time.perf_counter() - started
        return result, elapsed

    return wrapper


@contextmanager
def open_text(path, mode="r"):
    text_file = open(path, mode, encoding="utf-8")
    try:
        yield text_file
    finally:
        text_file.close()


@contextmanager
def timer(result):
    started = time.perf_counter()
    try:
        yield
    finally:
        result["seconds"] = time.perf_counter() - started

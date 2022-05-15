# Decorators and context managers

1. Count calls while preserving function metadata with `functools.wraps`.
2. Build a configurable retry decorator for expected exception types.
3. Measure a function without changing its implementation.
4. Wrap file ownership with `contextlib.contextmanager` and `finally`.
5. Record elapsed time even when a managed block raises an error.

Decorators should remain predictable: document whether they change return
values, retry side effects, or catch exceptions.

# Validation and exceptions

1. Raise a custom exception that preserves every validation error.
2. Translate conversion failures with `raise ... from ...`.
3. Normalize valid records before returning them.
4. Distinguish missing data from malformed data.
5. Recover by trying a sequence of candidate values.

Catch only exceptions you understand. Include enough context for the caller to
correct the input, and avoid broad `except Exception` blocks.

# Iterators and generators

1. Implement `__iter__` and `__next__` in a countdown iterator.
2. Yield nonblank file lines without loading the whole file.
3. Produce running totals one value at a time.
4. Batch any iterable with `itertools.islice`.
5. Consume only the first few values of an infinite or expensive input.
6. Build a lazy transformation pipeline from callables.

Use a generator when results can be produced independently and callers may not
need every value.

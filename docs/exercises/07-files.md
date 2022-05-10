# pathlib, CSV, and JSON

1. Open UTF-8 files through `pathlib.Path`.
2. Validate CSV headers before processing rows.
3. Add source line numbers to validation failures.
4. Filter valid records before exporting them.
5. Write consistently formatted JSON and create parent directories.
6. Reject a JSON document with the wrong top-level type.

Use `newline=""` with the `csv` module so it can handle line endings correctly.

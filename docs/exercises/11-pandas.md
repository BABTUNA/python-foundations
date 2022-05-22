# pandas analysis

1. Load a CSV into a DataFrame and verify required columns.
2. Parse dates and amounts, fill missing categories, and drop invalid rows.
3. Group spending by category and calculate count, sum, and mean.
4. Aggregate totals by calendar month.
5. Merge spending with a budget DataFrame and calculate remaining amounts.
6. Export a report without the DataFrame index.

Keep raw and cleaned frames separate so experiments do not unexpectedly modify
the caller's data.

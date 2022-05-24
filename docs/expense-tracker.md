# Expense tracker capstone

The capstone begins with three data classes:

- `Transaction` records a date, description, amount, and category.
- `Category` validates a reusable category name.
- `Budget` stores a category limit and calculates remaining funds.

Amounts use `Decimal` and are normalized to two places. Dates use
`datetime.date`, while IDs remain strings so imported records can preserve
their original identifiers.

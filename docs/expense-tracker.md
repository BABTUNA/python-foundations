# Expense tracker capstone

The capstone begins with three data classes:

- `Transaction` records a date, description, amount, and category.
- `Category` validates a reusable category name.
- `Budget` stores a category limit and calculates remaining funds.

Amounts use `Decimal` and are normalized to two places. Dates use
`datetime.date`, while IDs remain strings so imported records can preserve
their original identifiers.

## Storage

`ExpenseStore` writes transactions to `transactions.csv` and budgets to
`budgets.json` inside a caller-selected directory. Import skips transaction IDs
that are already present, so the same statement can be imported again without
duplicating expenses.

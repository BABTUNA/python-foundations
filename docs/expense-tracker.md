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

## Commands

```shell
expense-tracker --data-dir .expense-data import data/expense_import.csv
expense-tracker --data-dir .expense-data list
expense-tracker --data-dir .expense-data categorize tx-003 Dining
expense-tracker --data-dir .expense-data summarize
expense-tracker --data-dir .expense-data export reports/summary.json
```

Commands return `0` for success, `1` when a requested transaction is missing,
and `2` when stored data or input files are invalid.

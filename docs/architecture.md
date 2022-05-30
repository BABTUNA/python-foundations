# Architecture notes

The learning modules are intentionally independent. The expense tracker is the
only application layer and reuses the same techniques in one workflow.

```text
command-line arguments
        |
        v
 expenses.cli (argparse)
        |
        +----> Transaction / Category / Budget
        |
        v
 ExpenseStore
    |       |
    v       v
transactions.csv   budgets.json
```

## Responsibilities

- `expenses.models` validates dates, descriptions, categories, and decimal
  amounts without knowing how records are stored.
- `expenses.storage` owns CSV and JSON serialization and prevents duplicate
  transaction IDs during import.
- `expenses.cli` parses commands, coordinates storage operations, prints human
  readable output, and returns useful exit codes.
- The pandas module remains a separate lesson. The capstone uses the standard
  library so its stored files can be inspected and edited without pandas.

## Testing approach

Small functions use direct unit tests and pytest parameterization. File tests
use pytest's temporary directories. HTTP tests inject a fake Requests session,
so the suite never depends on a live service. Capstone integration tests call
the same `main` function as the console entry point and exercise complete
import, categorization, summary, and export workflows.

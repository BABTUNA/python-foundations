"""Command-line interface for the expense tracker capstone."""

import argparse
import json
from collections import defaultdict
from pathlib import Path

from python_foundations.expenses.storage import ExpenseStore


def build_parser():
    parser = argparse.ArgumentParser(
        prog="expense-tracker", description="Track and summarize expenses"
    )
    parser.add_argument(
        "--data-dir",
        default=".expense-data",
        help="directory containing transactions.csv and budgets.json",
    )
    subparsers = parser.add_subparsers(dest="command", required=True)

    import_parser = subparsers.add_parser("import", help="import transactions from CSV")
    import_parser.add_argument("csv_file")
    import_parser.set_defaults(handler=import_command)

    list_parser = subparsers.add_parser("list", help="list saved transactions")
    list_parser.add_argument("--category", help="only show one category")
    list_parser.set_defaults(handler=list_command)

    categorize_parser = subparsers.add_parser(
        "categorize", help="assign a category to one transaction"
    )
    categorize_parser.add_argument("transaction_id")
    categorize_parser.add_argument("category")
    categorize_parser.set_defaults(handler=categorize_command)

    summarize_parser = subparsers.add_parser(
        "summarize", help="show totals grouped by category"
    )
    summarize_parser.set_defaults(handler=summarize_command)

    export_parser = subparsers.add_parser("export", help="export a JSON summary")
    export_parser.add_argument("output_file")
    export_parser.set_defaults(handler=export_command)

    return parser


def totals_by_category(transactions):
    totals = defaultdict(lambda: 0)
    for transaction in transactions:
        totals[transaction.category] += transaction.amount
    return dict(sorted(totals.items()))


def import_command(args, store, output):
    count = store.import_transactions(args.csv_file)
    print(f"Imported {count} transaction(s).", file=output)
    return 0


def list_command(args, store, output):
    transactions = store.load_transactions()
    if args.category:
        transactions = [
            item
            for item in transactions
            if item.category.lower() == args.category.lower()
        ]
    for item in sorted(transactions, key=lambda transaction: transaction.spent_on):
        print(
            f"{item.transaction_id}  {item.spent_on}  "
            f"${item.amount:>8}  {item.category:<15}  {item.description}",
            file=output,
        )
    if not transactions:
        print("No transactions found.", file=output)
    return 0


def categorize_command(args, store, output):
    transactions = store.load_transactions()
    for transaction in transactions:
        if transaction.transaction_id == args.transaction_id:
            transaction.assign_category(args.category)
            store.save_transactions(transactions)
            print(
                f"Categorized {args.transaction_id} as {transaction.category}.",
                file=output,
            )
            return 0
    print(f"Transaction not found: {args.transaction_id}", file=output)
    return 1


def summarize_command(args, store, output):
    totals = totals_by_category(store.load_transactions())
    for category, amount in totals.items():
        print(f"{category:<20} ${amount:>10.2f}", file=output)
    print(f"{'Total':<20} ${sum(totals.values()):>10.2f}", file=output)
    return 0


def export_command(args, store, output):
    totals = totals_by_category(store.load_transactions())
    report = {
        "categories": {category: str(amount) for category, amount in totals.items()},
        "total": str(sum(totals.values())),
    }
    destination = Path(args.output_file)
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(
        json.dumps(report, indent=2, sort_keys=True) + "\n", encoding="utf-8"
    )
    print(f"Exported summary to {destination}.", file=output)
    return 0


def main(argv=None, output=None):
    import sys

    output = output or sys.stdout
    parser = build_parser()
    args = parser.parse_args(argv)
    store = ExpenseStore(args.data_dir)
    try:
        return args.handler(args, store, output)
    except (OSError, ValueError, json.JSONDecodeError) as exc:
        print(f"Error: {exc}", file=output)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())

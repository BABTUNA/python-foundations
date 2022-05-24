"""CSV and JSON persistence for expense tracker records."""

import csv
import json
from pathlib import Path

from python_foundations.expenses.models import Budget, Transaction


TRANSACTION_FIELDS = ["transaction_id", "spent_on", "description", "amount", "category"]


class ExpenseStore:
    def __init__(self, directory):
        self.directory = Path(directory)
        self.transactions_path = self.directory / "transactions.csv"
        self.budgets_path = self.directory / "budgets.json"

    def load_transactions(self):
        if not self.transactions_path.exists():
            return []
        with self.transactions_path.open(newline="", encoding="utf-8") as csv_file:
            reader = csv.DictReader(csv_file)
            if reader.fieldnames != TRANSACTION_FIELDS:
                raise ValueError("transaction CSV has unexpected columns")
            return [Transaction(**row) for row in reader]

    def save_transactions(self, transactions):
        self.directory.mkdir(parents=True, exist_ok=True)
        with self.transactions_path.open("w", newline="", encoding="utf-8") as csv_file:
            writer = csv.DictWriter(csv_file, fieldnames=TRANSACTION_FIELDS)
            writer.writeheader()
            for transaction in transactions:
                writer.writerow(
                    {
                        "transaction_id": transaction.transaction_id,
                        "spent_on": transaction.spent_on.isoformat(),
                        "description": transaction.description,
                        "amount": str(transaction.amount),
                        "category": transaction.category,
                    }
                )

    def add_transaction(self, transaction):
        transactions = self.load_transactions()
        if any(
            item.transaction_id == transaction.transaction_id for item in transactions
        ):
            raise ValueError(f"duplicate transaction id: {transaction.transaction_id}")
        transactions.append(transaction)
        self.save_transactions(transactions)

    def load_budgets(self):
        if not self.budgets_path.exists():
            return []
        with self.budgets_path.open(encoding="utf-8") as json_file:
            records = json.load(json_file)
        if not isinstance(records, list):
            raise ValueError("budgets JSON must contain a list")
        return [Budget(**record) for record in records]

    def save_budgets(self, budgets):
        self.directory.mkdir(parents=True, exist_ok=True)
        records = [
            {"category": budget.category, "limit": str(budget.limit)}
            for budget in budgets
        ]
        with self.budgets_path.open("w", encoding="utf-8") as json_file:
            json.dump(records, json_file, indent=2, sort_keys=True)
            json_file.write("\n")

    def import_transactions(self, source_path):
        source_path = Path(source_path)
        with source_path.open(newline="", encoding="utf-8") as csv_file:
            reader = csv.DictReader(csv_file)
            missing = set(TRANSACTION_FIELDS) - set(reader.fieldnames or [])
            if missing:
                raise ValueError(f"missing columns: {', '.join(sorted(missing))}")
            imported = [Transaction(**row) for row in reader]

        existing = self.load_transactions()
        existing_ids = {item.transaction_id for item in existing}
        new_items = []
        for item in imported:
            if item.transaction_id not in existing_ids:
                new_items.append(item)
                existing_ids.add(item.transaction_id)
        self.save_transactions(existing + new_items)
        return len(new_items)

"""Domain models for the expense tracker."""

from dataclasses import dataclass
from datetime import date
from decimal import Decimal, InvalidOperation


def as_money(value):
    try:
        amount = Decimal(str(value)).quantize(Decimal("0.01"))
    except (InvalidOperation, ValueError) as exc:
        raise ValueError("amount must be a number") from exc
    if amount < 0:
        raise ValueError("amount cannot be negative")
    return amount


def required_text(value, field_name):
    if value is None or not str(value).strip():
        raise ValueError(f"{field_name} is required")
    return str(value).strip()


@dataclass(frozen=True)
class Category:
    name: str

    def __post_init__(self):
        object.__setattr__(self, "name", required_text(self.name, "category name"))


@dataclass
class Transaction:
    transaction_id: str
    spent_on: date
    description: str
    amount: Decimal
    category: str = "Uncategorized"

    def __post_init__(self):
        self.transaction_id = required_text(self.transaction_id, "transaction_id")
        if isinstance(self.spent_on, str):
            self.spent_on = date.fromisoformat(self.spent_on)
        if not isinstance(self.spent_on, date):
            raise ValueError("spent_on must be a date")
        self.description = required_text(self.description, "description")
        self.amount = as_money(self.amount)
        self.category = required_text(self.category, "category")

    def assign_category(self, category):
        if isinstance(category, Category):
            category = category.name
        self.category = required_text(category, "category")


@dataclass(frozen=True)
class Budget:
    category: str
    limit: Decimal

    def __post_init__(self):
        object.__setattr__(self, "category", required_text(self.category, "category"))
        object.__setattr__(self, "limit", as_money(self.limit))

    def remaining(self, spent):
        return self.limit - as_money(spent)

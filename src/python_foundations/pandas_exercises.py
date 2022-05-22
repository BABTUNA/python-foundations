"""Tabular data cleaning and analysis with pandas 1.5."""

from pathlib import Path

import pandas as pd


REQUIRED_COLUMNS = {"date", "description", "category", "amount"}


def load_transactions(path):
    frame = pd.read_csv(path)
    missing = REQUIRED_COLUMNS - set(frame.columns)
    if missing:
        raise ValueError(f"missing columns: {', '.join(sorted(missing))}")
    return frame


def clean_transactions(frame):
    cleaned = frame.copy()
    cleaned["date"] = pd.to_datetime(cleaned["date"], errors="coerce")
    cleaned["description"] = cleaned["description"].astype(str).str.strip()
    cleaned["category"] = cleaned["category"].fillna("Uncategorized").str.strip()
    cleaned["amount"] = pd.to_numeric(cleaned["amount"], errors="coerce")
    cleaned = cleaned.dropna(subset=["date", "amount"])
    return cleaned.reset_index(drop=True)


def category_summary(frame):
    return (
        frame.groupby("category")["amount"]
        .agg(["count", "sum", "mean"])
        .reset_index()
        .sort_values("sum", ascending=False)
        .reset_index(drop=True)
    )


def monthly_summary(frame):
    working = frame.assign(month=frame["date"].dt.to_period("M").astype(str))
    return (
        working.groupby("month", as_index=False)["amount"]
        .sum()
        .rename(columns={"amount": "total"})
    )


def compare_with_budgets(frame, budgets):
    spending = (
        frame.groupby("category", as_index=False)["amount"]
        .sum()
        .rename(columns={"amount": "spent"})
    )
    comparison = budgets.merge(spending, on="category", how="left")
    comparison["spent"] = comparison["spent"].fillna(0)
    comparison["remaining"] = comparison["budget"] - comparison["spent"]
    return comparison.sort_values("category").reset_index(drop=True)


def export_summary(frame, path):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    frame.to_csv(path, index=False)

"""Reading and writing structured data with pathlib, csv, and json."""

import csv
import json
from pathlib import Path

from python_foundations.validation import ValidationError, validate_registration


def read_registrations_csv(path):
    path = Path(path)
    records = []
    with path.open(newline="", encoding="utf-8") as csv_file:
        reader = csv.DictReader(csv_file)
        required = {"name", "email", "age"}
        if reader.fieldnames is None or not required.issubset(reader.fieldnames):
            raise ValueError("CSV must contain name, email, and age columns")
        for line_number, row in enumerate(reader, start=2):
            try:
                records.append(validate_registration(row))
            except ValidationError as exc:
                raise ValidationError(
                    [f"line {line_number}: {message}" for message in exc.errors]
                ) from exc
    return records


def write_json(path, records):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as json_file:
        json.dump(records, json_file, indent=2, sort_keys=True)
        json_file.write("\n")


def read_json(path):
    path = Path(path)
    with path.open(encoding="utf-8") as json_file:
        data = json.load(json_file)
    if not isinstance(data, list):
        raise ValueError("JSON root must be a list")
    return data


def adults_only(records):
    return [record for record in records if int(record["age"]) >= 18]


def export_adults(csv_path, json_path):
    records = read_registrations_csv(csv_path)
    adults = adults_only(records)
    write_json(json_path, adults)
    return len(adults)

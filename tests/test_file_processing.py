import json

import pytest

from python_foundations import file_processing
from python_foundations.validation import ValidationError


def test_reads_and_normalizes_csv_records(tmp_path):
    source = tmp_path / "people.csv"
    source.write_text(
        "name,email,age\n Ada Lovelace ,ADA@EXAMPLE.COM,28\n",
        encoding="utf-8",
    )

    assert file_processing.read_registrations_csv(source) == [
        {"name": "Ada Lovelace", "email": "ada@example.com", "age": 28}
    ]


def test_rejects_missing_csv_columns(tmp_path):
    source = tmp_path / "people.csv"
    source.write_text("name,email\nAda,ada@example.com\n", encoding="utf-8")

    with pytest.raises(ValueError, match="name, email, and age"):
        file_processing.read_registrations_csv(source)


def test_reports_line_number_for_malformed_record(tmp_path):
    source = tmp_path / "people.csv"
    source.write_text("name,email,age\nAda,not-an-email,28\n", encoding="utf-8")

    with pytest.raises(ValidationError, match="line 2: email is invalid"):
        file_processing.read_registrations_csv(source)


def test_writes_and_reads_formatted_json(tmp_path):
    destination = tmp_path / "reports" / "people.json"
    records = [{"name": "Ada", "age": 28}]

    file_processing.write_json(destination, records)

    assert file_processing.read_json(destination) == records
    assert json.loads(destination.read_text(encoding="utf-8")) == records
    assert destination.read_text(encoding="utf-8").endswith("\n")


def test_read_json_rejects_object_root(tmp_path):
    source = tmp_path / "record.json"
    source.write_text('{"name": "Ada"}', encoding="utf-8")

    with pytest.raises(ValueError, match="root must be a list"):
        file_processing.read_json(source)


def test_export_adults_filters_and_serializes(tmp_path):
    source = tmp_path / "people.csv"
    destination = tmp_path / "adults.json"
    source.write_text(
        "name,email,age\nAda,ada@example.com,28\nSam,sam@example.com,16\n",
        encoding="utf-8",
    )

    assert file_processing.export_adults(source, destination) == 1
    assert file_processing.read_json(destination)[0]["name"] == "Ada"

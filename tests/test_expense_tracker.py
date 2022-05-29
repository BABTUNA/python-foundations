import io
import json
from decimal import Decimal

from python_foundations.expenses import Budget, Transaction
from python_foundations.expenses import cli
from python_foundations.expenses.storage import ExpenseStore


def run_cli(data_dir, *arguments):
    output = io.StringIO()
    exit_code = cli.main(["--data-dir", str(data_dir), *arguments], output=output)
    return exit_code, output.getvalue()


def write_import_file(path):
    path.write_text(
        "transaction_id,spent_on,description,amount,category\n"
        "tx-001,2022-05-02,Groceries,64.25,Food\n"
        "tx-002,2022-05-04,Bus pass,25.00,Transport\n"
        "tx-003,2022-05-09,Coffee,4.50,Uncategorized\n",
        encoding="utf-8",
    )


def test_complete_import_categorize_and_export_workflow(tmp_path):
    data_dir = tmp_path / "store"
    source = tmp_path / "statement.csv"
    report = tmp_path / "reports" / "summary.json"
    write_import_file(source)

    exit_code, output = run_cli(data_dir, "import", str(source))
    assert exit_code == 0
    assert "Imported 3 transaction(s)" in output

    exit_code, output = run_cli(data_dir, "categorize", "tx-003", "Dining")
    assert exit_code == 0
    assert "Categorized tx-003 as Dining" in output

    exit_code, output = run_cli(data_dir, "summarize")
    assert exit_code == 0
    assert "Dining" in output
    assert "$     93.75" in output

    exit_code, output = run_cli(data_dir, "export", str(report))
    assert exit_code == 0
    exported = json.loads(report.read_text(encoding="utf-8"))
    assert exported["categories"]["Dining"] == "4.50"
    assert exported["total"] == "93.75"


def test_import_is_idempotent(tmp_path):
    source = tmp_path / "statement.csv"
    write_import_file(source)

    assert run_cli(tmp_path / "store", "import", str(source))[0] == 0
    exit_code, output = run_cli(tmp_path / "store", "import", str(source))

    assert exit_code == 0
    assert "Imported 0 transaction(s)" in output
    assert len(ExpenseStore(tmp_path / "store").load_transactions()) == 3


def test_import_ignores_duplicate_ids_within_one_file(tmp_path):
    source = tmp_path / "duplicates.csv"
    source.write_text(
        "transaction_id,spent_on,description,amount,category\n"
        "tx-001,2022-05-02,Groceries,64.25,Food\n"
        "tx-001,2022-05-02,Groceries,64.25,Food\n",
        encoding="utf-8",
    )

    exit_code, output = run_cli(tmp_path / "store", "import", str(source))

    assert exit_code == 0
    assert "Imported 1 transaction(s)" in output
    assert len(ExpenseStore(tmp_path / "store").load_transactions()) == 1


def test_list_can_filter_by_category(tmp_path):
    source = tmp_path / "statement.csv"
    write_import_file(source)
    run_cli(tmp_path / "store", "import", str(source))

    exit_code, output = run_cli(tmp_path / "store", "list", "--category", "food")

    assert exit_code == 0
    assert "Groceries" in output
    assert "Bus pass" not in output


def test_missing_transaction_returns_one(tmp_path):
    exit_code, output = run_cli(tmp_path / "store", "categorize", "missing", "Food")
    assert exit_code == 1
    assert "Transaction not found" in output


def test_store_round_trips_budgets(tmp_path):
    store = ExpenseStore(tmp_path / "store")
    store.save_budgets([Budget("Food", "250.00"), Budget("Transport", "80")])

    budgets = store.load_budgets()
    assert budgets[0].limit == Decimal("250.00")
    assert budgets[0].remaining("64.25") == Decimal("185.75")


def test_transaction_model_normalizes_imported_values():
    transaction = Transaction(" tx-1 ", "2022-05-29", " Coffee ", "4.5")
    assert transaction.transaction_id == "tx-1"
    assert transaction.description == "Coffee"
    assert transaction.amount == Decimal("4.50")

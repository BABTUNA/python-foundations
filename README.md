# Python Foundations

A Python 3.10 learning project built around short exercises and an expense
tracker capstone.

The first eleven modules cover the language and common data tools. The final
package combines those lessons into a file-backed command-line application.

## Toolchain

| Tool | Version |
| --- | --- |
| Python | 3.10 |
| pytest | 7.2.0 |
| Black | 22.12.0 |
| Requests | 2.28.1 |
| pandas | 1.5.2 |

## Setup

```shell
python3.10 -m venv .venv
```

Activate the environment on macOS or Linux:

```shell
source .venv/bin/activate
```

Activate it on Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

Install the pinned late-2022 toolchain:

```shell
python -m pip install --upgrade pip
python -m pip install -r requirements-dev.txt
```

See [the curriculum](docs/curriculum.md) for the recommended learning order.

## Repository map

```text
python-foundations/
|-- data/                         sample CSV inputs
|-- docs/
|   |-- exercises/                guides for modules 1-11
|   |-- curriculum.md             objectives and recommended order
|   |-- expense-tracker.md        capstone commands and models
|   |-- architecture.md           application structure
|   `-- retrospective.md          lessons learned and next steps
|-- src/python_foundations/
|   |-- basics.py                 values, types, and operators
|   |-- control_flow.py           conditions, loops, and match
|   |-- functions.py              arguments, scope, and callables
|   |-- collection_utils.py       collection transformations
|   |-- models.py                 classes and data classes
|   |-- validation.py             custom exceptions and validation
|   |-- file_processing.py        pathlib, CSV, and JSON
|   |-- iterators.py              iterators, generators, and batching
|   |-- decorators.py             decorators and context managers
|   |-- api_client.py             Requests client and pagination
|   |-- pandas_exercises.py       DataFrame analysis
|   `-- expenses/                 expense tracker capstone
|-- tests/                        pytest unit and integration tests
|-- pyproject.toml                Black and pytest configuration
|-- setup.cfg                     package metadata and dependencies
`-- requirements-dev.txt          pinned development environment
```

## Recommended learning path

| Step | Topic | Example | Exercise guide |
| ---: | --- | --- | --- |
| 1 | Values and operators | `basics.py` | [01-values-and-types](docs/exercises/01-values-and-types.md) |
| 2 | Control flow | `control_flow.py` | [02-control-flow](docs/exercises/02-control-flow.md) |
| 3 | Functions and imports | `functions.py` | [03-functions-and-modules](docs/exercises/03-functions-and-modules.md) |
| 4 | Collections | `collection_utils.py` | [04-collections](docs/exercises/04-collections.md) |
| 5 | Classes | `models.py` | [05-classes](docs/exercises/05-classes.md) |
| 6 | Exceptions | `validation.py` | [06-validation](docs/exercises/06-validation.md) |
| 7 | CSV and JSON | `file_processing.py` | [07-files](docs/exercises/07-files.md) |
| 8 | Generators | `iterators.py` | [08-iterators](docs/exercises/08-iterators.md) |
| 9 | Decorators | `decorators.py` | [09-decorators](docs/exercises/09-decorators.md) |
| 10 | HTTP clients | `api_client.py` | [10-http-apis](docs/exercises/10-http-apis.md) |
| 11 | pandas | `pandas_exercises.py` | [11-pandas](docs/exercises/11-pandas.md) |
| 12 | Capstone | `expenses/` | [Expense tracker](docs/expense-tracker.md) |

## Run the checks

```shell
pytest
black --check src tests
```

## Expense tracker sample session

```shell
expense-tracker --data-dir .expense-data import data/expense_import.csv
# Imported 3 transaction(s).

expense-tracker --data-dir .expense-data categorize tx-003 Dining
# Categorized tx-003 as Dining.

expense-tracker --data-dir .expense-data summarize
# Dining              $      4.50
# Food                $     64.25
# Transport           $     25.00
# Total               $     93.75

expense-tracker --data-dir .expense-data export reports/summary.json
# Exported summary to reports/summary.json.
```

## Project guides

- [Curriculum](docs/curriculum.md)
- [Expense tracker usage](docs/expense-tracker.md)
- [Architecture notes](docs/architecture.md)
- [Retrospective](docs/retrospective.md)

## Repository recovery disclosure

This repository was reconstructed in 2026 from surviving project notes after
the original repository was accidentally deleted. The commit dates preserve
the documented April-May 2022 development timeline. This is a reconstruction
of the work rather than the original Git object database.

## License

MIT

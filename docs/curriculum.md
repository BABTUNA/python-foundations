# Python foundations curriculum

## Learning objectives

By the end of the project, a learner should be able to:

1. Use Python's core types, expressions, control flow, and functions.
2. Choose suitable collections and write clear transformations.
3. Model a small domain with classes and data classes.
4. Validate input and handle expected failures without hiding errors.
5. Process CSV and JSON data with the standard library.
6. Build lazy pipelines, decorators, and context managers.
7. Consume an HTTP API and analyze tabular data with pandas.
8. Assemble and test a useful command-line application.

## Modules

| Module | Topics | Main outcome |
| --- | --- | --- |
| 1 | Values, types, operators | Convert, calculate, and format values |
| 2 | Control flow | Express decisions and repetition |
| 3 | Functions and modules | Organize reusable behavior |
| 4 | Collections | Group, filter, deduplicate, and sort data |
| 5 | Classes and data classes | Model state and relationships |
| 6 | Validation and exceptions | Report and recover from invalid input |
| 7 | Files, CSV, and JSON | Read and write structured records |
| 8 | Iterators and generators | Build memory-efficient pipelines |
| 9 | Decorators and context managers | Reuse cross-cutting behavior |
| 10 | HTTP APIs | Handle requests, pagination, and failures |
| 11 | pandas | Clean, join, aggregate, and export data |

## Exercises

Each module has examples in `src/python_foundations` and a matching guide in
`docs/exercises`. Start with the guide, solve the prompts, and then compare your
work with the implementation and tests.

## Capstone

The expense tracker combines data classes, validation, CSV and JSON
persistence, grouping, and an `argparse` command-line interface. The final
workflow imports transactions, assigns categories, summarizes spending against
budgets, and exports reports.

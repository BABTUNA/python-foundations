# Project retrospective

## What worked well

Short modules made it possible to focus on one Python feature at a time. The
expense tracker provided a reason to reuse data classes, `Decimal`, file
handling, grouping, and command parsing instead of leaving them as isolated
examples.

Dependency injection stayed small and practical. Passing a session into the
API client made network behavior testable, and passing an output stream into
the CLI kept integration tests simple.

## What I would change next

- Write CSV and JSON changes through a temporary file before replacing stored
  data, so an interrupted save cannot leave a partial file.
- Add date ranges and budget comparisons to the summary command.
- Support OFX or bank-specific statement formats through import adapters.
- Validate ISO dates with friendlier line-numbered import errors.
- Add type checking after the examples introduce annotations more thoroughly.

## Recovery note

The original repository was accidentally deleted. This reconstruction follows
the surviving curriculum outline and commit plan. Author and committer dates
match the documented 2022 schedule, but commit hashes differ from the deleted
repository.

# Contributing to DataSarthi

Run `python -m unittest discover -s tests` from the project root. Use synthetic data in examples and tests.

For a bug report, include a minimal CSV, the command, Python version, expected counts and actual counts. Remove customer names, identifiers and private column names.

For a change, add a regression test and explain any change to JSON or exit codes. Keep the default scan streaming and avoid runtime dependencies.

## Useful extensions

- Add an opt-in minimum row count for empty exports. Keep header-only files valid by default. Cover malformed rows and a boundary of exactly N valid records.
- Support a required-column list. Document how whitespace, case and duplicate names affect matches. Return positions where helpful without printing cell values.

Check open issues and pull requests for overlapping work before starting.

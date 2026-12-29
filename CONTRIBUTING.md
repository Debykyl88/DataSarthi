# Contributing to DataSarthi

Run `python -m unittest discover -s tests` from the project root. Use synthetic data in examples and tests.

For a bug report, include a minimal CSV, the command, Python version, expected counts and actual counts. Remove customer names, identifiers and private column names.

For a change, add a regression test and explain any change to JSON or exit codes. Keep the default scan streaming and avoid runtime dependencies.

## Test a change

Check open issues and pull requests for overlapping work. Include a small CSV fixture that demonstrates the problem. Check the JSON output and exit code separately. For CLI changes, test the new flag alone and together with --fail-on-issues.

A useful starting point is to try exports from different spreadsheet tools with fictional data. Report differences in quoting, delimiters or whitespace with the smallest example that reproduces the issue.

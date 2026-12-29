# DataSarthi

Catch broken CSV exports before they enter a dashboard or a Pandas notebook. DataSarthi scans one record at a time, needs only Python 3.9+ and leaves the input untouched.

[Run the demo in Colab](https://colab.research.google.com/github/DevilRangbaaz/DataSarthi/blob/main/demo.ipynb) · [Example JSON](example.json) · [Contribution guide](CONTRIBUTING.md)

## Try the sample

From a copy of this repository, run

```sh
python datasarthi.py sample.csv --missing NA --html report.html
```

Open the newly created report.html in a browser. The sample contains three valid orders and one malformed record. Record 3 lacks an amount field. Record 2 has a padded city and an NA amount. The comma inside "Pune, India" is part of the city.

| Column | Missing | Padded |
| --- | ---: | ---: |
| order_id | 0 | 0 |
| city | 0 | 1 |
| amount | 1 | 0 |

## Try one change and share the result

In the [Colab demo](https://colab.research.google.com/github/DevilRangbaaz/DataSarthi/blob/main/demo.ipynb), run all cells. Change `003,Mumbai` to `003,Mumbai,250` in the last cell and rerun it. You should see four valid records and zero malformed records. The missing amount in record 2 should remain visible.

[Share feedback](https://github.com/DevilRangbaaz/DataSarthi/issues/new?template=feedback.md) · [Report a bug](https://github.com/DevilRangbaaz/DataSarthi/issues/new?template=bug.md)

GitHub issues are public. Use fictional examples only.

### First contribution

- [Catch a daily export with too few valid records](https://github.com/DevilRangbaaz/DataSarthi/issues/1)
- [Detect missing column names before import](https://github.com/DevilRangbaaz/DataSarthi/issues/2)

See [all open beginner issues](https://github.com/DevilRangbaaz/DataSarthi/issues?q=is%3Aissue+is%3Aopen+label%3A%22good+first+issue%22) and check for existing pull requests before starting.

## Install locally

From the project folder, run `python -m pip install .`. This adds the datasarthi command.

```sh
datasarthi sample.csv --missing NA --fail-on-issues
datasarthi sample.csv --min-rows 1 --require-column city --require-column amount
```

JSON goes to standard output. Exit code 0 means the scan completed. With --fail-on-issues, exit code 1 means the scan found malformed records, empty or duplicate headers, missing cells or padded values. Code 2 indicates an input, argument or output error. HTML output uses a new filename to avoid overwriting data.

The second command checks that the export has at least one valid record and both named columns.
Either check can fail independently of `--fail-on-issues`. A failed check exits with code 1
and explains the problem on standard error without changing the JSON report.

- `--min-rows N` accepts a nonnegative integer (default 0). The header and records with the wrong field count do not count.
- Repeat `--require-column NAME` for each required header. Matching ignores surrounding whitespace and case. Blank requests are invalid. Duplicate headers satisfy the name check but still fail `--fail-on-issues`.

## Python

```python
from datasarthi import audit, has_issues, render_html

report = audit("sample.csv", missing=["", "NA"])
if has_issues(report):
    print(report["malformed_examples"])
```

## Counting rules

- Use UTF-8 with or without a BOM. Use `--delimiter ";"` for semicolon exports.
- Header comparisons ignore outer spaces and case. Repeated names retain separate positions.
- Empty and whitespace-only cells count as missing by default. Repeat --missing for extra case-insensitive markers. A cell can be both padded and missing.
- Counts and percentages exclude rows with the wrong number of fields. The first five such records are listed by position after the header. Quoted line breaks stay in the same record.
- Reports contain column names and aggregate counts. Review the headers before sharing. Invalid quotes can stop parsing. A header-only file has no data to assess. Dates, types and duplicate data rows are outside the current checks.

MIT license. Developed with AI assistance.

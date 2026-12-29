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

## Install locally

From the project folder, run `python -m pip install .`. This adds the datasarthi command.

```sh
datasarthi sample.csv --missing NA --fail-on-issues
```

JSON goes to standard output. Exit code 0 means the scan completed. With --fail-on-issues, exit code 1 means the scan found malformed records, empty or duplicate headers, missing cells or padded values. Code 2 indicates an input, argument or output error. HTML output uses a new filename to avoid overwriting data.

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

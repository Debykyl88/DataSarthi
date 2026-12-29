# DataSarthi

Audit UTF-8 CSV exports before loading them into Pandas or Excel. Python 3.9+
is enough. The scanner reads one record at a time and leaves the file untouched.

## Try it

    python datasarthi.py sample.csv --missing NA

Expect 3 valid rows and one short row (data record 3). The city field has
one padded value and the amount field has one missing value. See example.json.
Use --delimiter ";" for semicolon exports. Repeat --missing for other markers.

## Python

    from datasarthi import audit
    report = audit("sample.csv", missing=["", "NA"])
    print(report["columns"])

Header comparisons ignore surrounding spaces and case. Positions start at 1.
Missing values default to empty or whitespace. Column counts exclude records
with the wrong field count. The first five malformed record numbers exclude
the header and count a multiline field as part of one record. Invalid quoting
can stop parsing. Reports contain header names but omit data values. Review
column names before sharing. This version does not validate types or dates.

## Contributing

Run python -m unittest discover -s tests before opening a pull request.
Include a small synthetic CSV, expected output and a regression test for
bugs. Never upload private customer exports. Useful extensions include
configurable header aliases and an optional failure threshold for CI.

MIT license. Initial implementation prepared with AI assistance.

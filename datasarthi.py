"""Audit CSV files without changing values or loading the entire file."""
import argparse
import csv
import json
from collections import Counter
from pathlib import Path


def audit(path, delimiter=",", missing=("",), sample_limit=5):
    """Return aggregate counts and malformed record positions, never cell values."""
    if sample_limit < 0:
        raise ValueError("sample_limit must be nonnegative")
    markers = {v.strip().casefold() for v in missing}
    with Path(path).open(encoding="utf-8-sig", newline="") as stream:
        reader = csv.reader(stream, delimiter=delimiter, strict=True)
        header = [h.strip() for h in next(reader, [])]
        if not header:
            raise ValueError("Expected a CSV header")
        counts = Counter(h.casefold() for h in header)
        columns = [dict(position=i, name=h, duplicate=counts[h.casefold()] > 1,
                        missing=0, padded=0) for i, h in enumerate(header, 1)]
        valid = invalid = 0
        examples = []
        for index, row in enumerate(reader, 1):
            if len(row) != len(columns):
                invalid += 1
                if len(examples) < sample_limit:
                    examples.append(dict(record=index, fields=len(row)))
                continue
            valid += 1
            for col, value in zip(columns, row):
                clean = value.strip()
                col["missing"] += clean.casefold() in markers
                col["padded"] += clean != value
    return dict(valid_records=valid, malformed_records=invalid,
                malformed_examples=examples, columns=columns)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file")
    parser.add_argument("--delimiter", default=",")
    parser.add_argument("--missing", action="append", default=[""])
    args = parser.parse_args()
    try:
        report = audit(args.file, args.delimiter, args.missing)
    except (OSError, ValueError, TypeError, csv.Error) as exc:
        parser.error(str(exc))
    print(json.dumps(report, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()

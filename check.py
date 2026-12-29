"""Check product CSVs locally with Python 3.9+. No network or dependencies."""
import argparse
import csv
import re
import sys


def check(stream):
    rows = csv.reader(stream, strict=True)
    header = next(rows, [])
    if [v.strip().lower() for v in header] != ["sku", "name", "price"]:
        raise ValueError("Expected this header: sku,name,price")
    first = {}
    count = 0
    issues = []
    for row in rows:
        if not row:
            continue
        count += 1
        if len(row) != 3:
            issues.append((count, "expected 3 fields"))
            continue
        sku, name, price = (value.strip() for value in row)
        if not sku:
            issues.append((count, "empty SKU"))
        elif sku in first:
            issues.append((count, f"duplicate SKU of row {first[sku]}"))
        else:
            first[sku] = count
        if not name:
            issues.append((count, "empty name"))
        if not price:
            issues.append((count, "empty price"))
        elif not re.fullmatch(r"[0-9]+(?:[.][0-9]{1,2})?", price):
            issues.append((count, "invalid price"))
    if not count:
        raise ValueError("Add at least one product below the header")
    return count, issues


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", help="UTF-8 CSV file")
    args = parser.parse_args()
    try:
        with open(args.file, encoding="utf-8-sig", newline="") as stream:
            count, issues = check(stream)
    except (OSError, ValueError, csv.Error) as error:
        print(f"Cannot check input: {error}", file=sys.stderr)
        return 2
    for row, message in issues:
        print(f"Row {row}: {message}")
    print(f"{count} products, {len(issues)} issues")
    return int(bool(issues))


if __name__ == "__main__":
    sys.exit(main())

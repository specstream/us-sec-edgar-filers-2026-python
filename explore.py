#!/usr/bin/env python3
"""Zero dependency Python stdlib explorer for SpecStream 2026 open dataset CSV."""
import argparse
import csv
from collections import Counter
from pathlib import Path


def main() -> None:
    parser = argparse.ArgumentParser(description="Explore SpecStream 2026 open dataset CSV")
    parser.add_argument("--csv", default="data.csv", help="Path to CSV file")
    parser.add_argument("--search", default="", help="Case insensitive substring filter")
    parser.add_argument("--group-by", default="", help="Column name to count top values")
    parser.add_argument("--limit", type=int, default=10, help="Max rows to print")
    args = parser.parse_args()

    path = Path(args.csv)
    with path.open(newline="", encoding="utf-8") as handle:
        reader = csv.DictReader(handle)
        rows = list(reader)

    if args.search:
        q = args.search.lower()
        rows = [r for r in rows if any(q in (v or "").lower() for v in r.values())]

    print(f"Matched {len(rows):,} rows in {path.name}")
    if args.group_by:
        counts = Counter((r.get(args.group_by) or "").strip() for r in rows)
        for val, cnt in counts.most_common(args.limit):
            print(f"  {cnt:>6}  {val or '(blank)'}")
    else:
        for r in rows[: args.limit]:
            print(" | ".join(f"{k}={v}" for k, v in list(r.items())[:5]))


if __name__ == "__main__":
    main()

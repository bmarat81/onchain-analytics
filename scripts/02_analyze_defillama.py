"""
Project 1, step 2 — read the saved CSV and produce the summary numbers.

Run:  python scripts/02_analyze_defillama.py
"""

import csv
from pathlib import Path

PROJECT_DIR = Path(__file__).resolve().parent.parent
DATA_FILE = PROJECT_DIR / "data" / "defillama_top20.csv"


def load_rows():
    if not DATA_FILE.exists():
        raise SystemExit(
            "No data file yet. Run first:  python scripts/01_fetch_defillama.py"
        )
    with DATA_FILE.open(encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


def to_float(value):
    if not value:
        return None
    try:
        return float(value)
    except ValueError:
        return None


def main():
    rows = load_rows()
    if not rows:
        raise SystemExit("The CSV is empty.")

    tvls = [to_float(row["tvl"]) or 0 for row in rows]
    changes_7d = [to_float(row["change_7d"]) for row in rows]
    changes_1m = [to_float(row["change_1m"]) for row in rows]
    changes_7d_clean = [value for value in changes_7d if value is not None]
    changes_1m_clean = [value for value in changes_1m if value is not None]

    total = sum(tvls)
    up_7d = sum(1 for value in changes_7d_clean if value > 0)
    down_7d = sum(1 for value in changes_7d_clean if value < 0)

    print(f"Protocols analysed: {len(rows)}")
    print(f"Total TVL (top {len(rows)}): ${total:,.0f}")
    print(f"Leader: {rows[0]['name']} — ${tvls[0]:,.0f}")
    print(f"Top 3 share: {sum(tvls[:3]) / total * 100:.1f}% of the top-{len(rows)} TVL")
    print()
    print(f"7-day change: {up_7d} up / {down_7d} down")
    if changes_7d_clean:
        print(f"  median:  {sorted(changes_7d_clean)[len(changes_7d_clean) // 2]:+.2f}%")
        print(f"  best:    {max(changes_7d_clean):+.2f}%")
        print(f"  worst:   {min(changes_7d_clean):+.2f}%")
    if changes_1m_clean:
        print(f"30-day change median: {sorted(changes_1m_clean)[len(changes_1m_clean) // 2]:+.2f}%")

    print("\nBy category:")
    by_category = {}
    for row in rows:
        by_category.setdefault(row["category"] or "other", []).append(
            to_float(row["tvl"]) or 0
        )
    for category, values in sorted(
        by_category.items(), key=lambda item: sum(item[1]), reverse=True
    ):
        print(f"  {category:<22} {len(values):>2} protocols  ${sum(values):>16,.0f}")

    print("\nBiggest 7-day movers:")
    movers = [
        (row["name"], to_float(row["change_7d"]))
        for row in rows
        if to_float(row["change_7d"]) is not None
    ]
    for name, change in sorted(movers, key=lambda item: item[1], reverse=True)[:3]:
        print(f"  + {name:<32} {change:+.2f}%")
    for name, change in sorted(movers, key=lambda item: item[1])[:3]:
        print(f"  - {name:<32} {change:+.2f}%")


if __name__ == "__main__":
    main()

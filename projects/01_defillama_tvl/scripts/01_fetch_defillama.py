"""
Project 1, step 1 — download DeFi protocol data from the DefiLlama public API,
clean it, rank by TVL and save the top 20 to CSV.

Run:  python scripts/01_fetch_defillama.py   (from the project folder)
"""

import json
import urllib.request
from pathlib import Path

API_URL = "https://api.llama.fi/protocols"
TOP_N = 20
PROJECT_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = PROJECT_DIR / "data"
OUTPUT_FILE = DATA_DIR / "defillama_top20.csv"

FIELDS = [
    "name",
    "symbol",
    "category",
    "chains",
    "tvl",
    "change_1h",
    "change_1d",
    "change_7d",
    "mcap",
]


def fetch_protocols():
    """Download the raw protocol list as a list of dicts."""
    print(f"Fetching {API_URL} ...")
    request = urllib.request.Request(
        API_URL,
        headers={"User-Agent": "onchain-analytics/1.0 (learning project)"},
    )
    with urllib.request.urlopen(request, timeout=60) as response:
        payload = json.loads(response.read().decode("utf-8"))
    print(f"Got {len(payload)} protocols.")
    return payload


def to_float(value):
    """Safe numeric cast: None, '', 'None' and '-' become None."""
    if value is None or value == "":
        return None
    try:
        return float(value)
    except (TypeError, ValueError):
        return None


def clean(protocols):
    """Keep only the fields we need, with TVL as a number."""
    rows = []
    for protocol in protocols:
        tvl = to_float(protocol.get("tvl"))
        if tvl is None or tvl <= 0:
            continue  # dead protocol or no TVL
        rows.append(
            {
                "name": protocol.get("name") or "",
                "symbol": protocol.get("symbol") or "",
                "category": protocol.get("category") or "",
                "chains": ",".join(protocol.get("chains") or []),
                "tvl": round(tvl, 2),
                "change_1h": to_float(protocol.get("change_1h")),
                "change_1d": to_float(protocol.get("change_1d")),
                "change_7d": to_float(protocol.get("change_7d")),
                "mcap": to_float(protocol.get("mcap")),
            }
        )
    print(f"Kept {len(rows)} protocols with a usable TVL.")
    return rows


def rank_and_save(rows):
    """Sort by TVL descending, keep top N, write CSV."""
    rows.sort(key=lambda row: row["tvl"], reverse=True)
    top = rows[:TOP_N]
    DATA_DIR.mkdir(parents=True, exist_ok=True)

    with OUTPUT_FILE.open("w", encoding="utf-8", newline="") as handle:
        handle.write(",".join(FIELDS) + "\n")
        for row in top:
            handle.write(
                ",".join(
                    "" if row[field] is None else str(row[field]) for field in FIELDS
                )
                + "\n"
            )

    total_tvl = sum(row["tvl"] for row in rows)
    top_tvl = sum(row["tvl"] for row in top)
    share = top_tvl / total_tvl * 100 if total_tvl else 0

    print(f"\nSaved top {len(top)} to {OUTPUT_FILE}")
    print(f"Top {TOP_N} TVL:      ${top_tvl:,.0f}")
    print(f"All protocols TVL:   ${total_tvl:,.0f}")
    print(f"Share of the market: {share:.1f}%")
    print("\nRank  Protocol                          TVL ($)")
    for index, row in enumerate(top, start=1):
        print(f"{index:>4}. {row['name'][:32]:<32} {row['tvl']:>16,.0f}")

    return top


def main():
    protocols = fetch_protocols()
    rows = clean(protocols)
    rank_and_save(rows)


if __name__ == "__main__":
    main()

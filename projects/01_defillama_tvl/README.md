# Project 1 — Top DeFi protocols by TVL

**Question:** Which DeFi protocols currently hold the most value, and how fast is that value growing or shrinking?

**Data source:** DefiLlama public API — https://api.llama.fi/protocols (no key, no account, free).

**Why it matters for a junior analyst:** this is the exact shape of a routine crypto-team request — "pull the current state of the market, rank it, and tell me what changed". The skills on display are fetching a public API, handling a messy JSON schema, cleaning, ranking, and summarising — nothing exotic, everything reusable.

## Files

- `scripts/01_fetch_defillama.py` — download, clean, rank, save
- `scripts/02_analyze_defillama.py` — load the CSV and produce the summary numbers
- `data/` — CSV output (gitignored, it regenerates in seconds)
- `output/` — charts and findings (to be added)

## How to run

```bash
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt

python scripts/01_fetch_defillama.py
python scripts/02_analyze_defillama.py
```

## Method

1. GET https://api.llama.fi/protocols — a JSON list of protocol objects.
2. Keep the fields that matter: name, symbol, category, chains, tvl, change_1d, change_7d, change_1m, mcap.
3. Drop rows with missing TVL (dead protocols) and non-numeric values.
4. Sort by TVL descending, keep the top 20.
5. Save to `data/defillama_top20.csv` with UTF-8 encoding.
6. Summary: total TVL of the top 20, share of the whole market, and how many protocols are up vs down over 7 days.

## Findings

*(to be filled after the first run — numbers, not adjectives)*

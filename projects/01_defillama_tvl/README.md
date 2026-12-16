# Project 1 — Top DeFi protocols by TVL

**Question:** Which DeFi protocols currently hold the most value, and how fast is that value growing or shrinking?

**Data source:** DefiLlama public API — https://api.llama.fi/protocols (no key, no account, free).

**Why it matters for a junior analyst:** this is the exact shape of a routine crypto-team request — "pull the current state of the market, rank it, and tell me what changed". The skills on display are fetching a public API, handling a messy JSON schema, cleaning, ranking, and summarising — nothing exotic, everything reusable.

**Status:** script run and verified on 13.12.2026 — numbers below are real, not illustrative.

## Files

- `scripts/01_fetch_defillama.py` — download, clean, rank, save
- `scripts/02_analyze_defillama.py` — load the CSV and produce the summary numbers
- `scripts/03_load_sqlite.py` — load the same CSV into SQLite for the SQL edition
- `sql/01_analysis.sql` — the same metrics computed in SQL (9 queries)
- `sql/README.md` — SQL techniques used and a cross-check table against the Python edition
- `requirements.txt` — dependencies for this project (also kept at the repo root)
- `data/` — CSV and SQLite output (gitignored, it regenerates in seconds)
- `output/` — charts and findings

## How to run

Everything below runs **from this folder**:

```bash
cd projects/01_defillama_tvl

python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt

python scripts/01_fetch_defillama.py
python scripts/02_analyze_defillama.py
```

For the SQL edition, add:

```bash
python scripts/03_load_sqlite.py
sqlite3 data/defillama.sqlite < sql/01_analysis.sql
```

## Method

1. GET https://api.llama.fi/protocols — a JSON list of protocol objects.
2. Keep the fields that matter: name, symbol, category, chains, tvl, change_1h, change_1d, change_7d, mcap.
3. Drop rows with missing TVL (dead protocols) and non-numeric values.
4. Sort by TVL descending, keep the top 20.
5. Save to `data/defillama_top20.csv` with UTF-8 encoding.
6. Summary: total TVL of the top 20, share of the whole market, and how many protocols are up vs down over 7 days.

## Findings (run of 13.12.2026)

**Market shape.** The API returned 9,241 protocol records; 5,591 have a usable TVL. The top 20 hold **$250.2 bn**, which is **67.1%** of all tracked TVL ($373.0 bn). The top 3 alone — Binance CEX, OKX, Lido — hold **54.6%** of that top-20 total: the market is extremely concentrated, and any "average protocol" is a fiction.

**What is actually in the top 20.** Seven of the twenty are centralised exchanges (CEX) and hold **66.0%** of the top-20 TVL ($165.1 bn). The rest: bridges ($27.9 bn), lending ($21.0 bn), liquid staking ($19.9 bn), one staking pool ($7.5 bn), one basis-trading protocol ($4.7 bn) and one CDP ($4.0 bn). So the headline "DeFi TVL" is mostly exchange balances — a framing issue worth flagging in any report.

**Direction.** The market was rising: 17 of the top 20 were up over 7 days and only 3 down; median 7-day change **+3.46%**, median 1-day **+0.26%**, median 1-hour **0.00%** (a flat hour — the market was quiet intraday).

**Movers.** Best 7-day: Robinhood **+18.25%**, Sky Lending **+14.17%**, Morpho Blue **+7.18%**. Worst: Aave V3 **-1.33%**, Hyperliquid Bridge **-2.07%**, TENET **-4.17%**. Note that Aave V3 — the largest DeFi-native protocol in the list — is the one protocol in the top 20 that did not grow, which is a more interesting fact than the raw leaderboard.

**Caveats.** TVL is a USD value and moves with the price of the underlying assets, so a rising TVL can mean "prices went up", not "more capital arrived". The 30-day change field is not available in this endpoint, so the analysis stays on 1h/1d/7d windows.

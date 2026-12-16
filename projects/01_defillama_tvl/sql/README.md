# SQL edition — same project, second tool

The project answers one question with two implementations. The numbers must be identical; that is the point.

- `scripts/03_load_sqlite.py` — loads the cleaned CSV into SQLite (`data/defillama.sqlite`), one table `protocols`.
- `sql/01_analysis.sql` — nine queries covering concentration, category split, direction, medians, movers and chain counts.

## Run

```bash
cd projects/01_defillama_tvl
pip install -r requirements.txt
python scripts/01_fetch_defillama.py
python scripts/03_load_sqlite.py
sqlite3 data/defillama.sqlite < sql/01_analysis.sql
```

Any SQLite client works: DBeaver, DataGrip, DB Browser, or the browser-based sqliteviewer.

## SQL techniques on display

- `WITH ... AS` CTEs to name a subquery instead of nesting it.
- A `VIEW` (`top20`) as the shared base for every query.
- `ROW_NUMBER() OVER (...)` + `COUNT() OVER ()` for a median that does not hardcode the row count — the classic junior mistake is `LIMIT 1 OFFSET 10` written for one specific data size.
- `SUM(CASE WHEN ... THEN 1 ELSE 0 END)` for conditional counting.
- `ROUND(x, 2)` everywhere, so the output is ready to paste into a report.

## Cross-check against the Python edition

| Metric | Python (`02_analyze_defillama.py`) | SQL (`sql/01_analysis.sql`) |
|---|---|---|
| Top-20 TVL | $250,200,602,736 | $250,200,602,736 |
| Share of tracked market | 67.1% | 67.1% |
| Top-3 share of the whole market | 36.6% | 36.6% |
| CEX share of the top 20 | 66.0% | 66.0% |
| 7-day up / down | 17 / 3 | 17 / 3 |
| Median 7-day change | +3.46% | +3.46% |
| Median 1-day change | +0.26% | +0.26% |
| Best movers | Robinhood +18.25, Sky Lending +14.17, Morpho Blue +7.18 | identical |
| Worst movers | TENET -4.17, Hyperliquid Bridge -2.07, Aave V3 -1.33 | identical |

Both editions were run against the same live data on 13.12.2026 and agree on every figure.

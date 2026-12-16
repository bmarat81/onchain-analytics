# Progress log

Counting completed tasks, not finished courses.

## 2026

- **13.12.2026** — Stepik SQL 63054: completed exercise 1 (first SQL query written and checked).
- **13.12.2026** — Created this public repo as a portfolio home for on-chain analytics work.
- **13.12.2026** — Repo set up: README, topics (sql, python, pandas, defi, data-analysis, blockchain), Python.
- **13.12.2026** — Project 1 scaffold committed: DefiLlama top-20 TVL fetch + analysis scripts, project README, requirements.txt.
- **13.12.2026** — Project 1 run and verified: numbers captured in `projects/01_defillama_tvl/README.md`. Fixed a field-name bug (`change_1m` does not exist in the API; it is `change_1h` / `change_1d` / `change_7d`).
- **13.12.2026** — Stepik SQL 63054: exercises 2 and 3 completed. **Running total: 3 exercises.**
- **13.12.2026** — SQL edition of project 1 committed: `scripts/03_load_sqlite.py`, `sql/01_analysis.sql` (9 queries), `sql/README.md`. All SQL numbers verified against the Python edition on live data — every figure matches.
- **15.12.2026** — Stepik SQL 63054: exercise 4 completed — `CREATE TABLE book` (data types, `PRIMARY KEY`, `AUTO_INCREMENT`, `VARCHAR`, `DECIMAL(8,2)`). **Running total: 4 exercises.**
- **16.12.2026** — Stepik SQL 63054: exercise 5 completed — `INSERT` into `book` with quoted text values, auto-increment id, verified `Affected rows: 1`.
- **16.12.2026** — Stepik SQL 63054: exercise 6 completed — `SELECT * FROM book` (full table dump, 5 rows).
- **16.12.2026** — Stepik SQL 63054: exercise 7 completed — `SELECT author, title, price FROM book` (explicit column list, custom column order). **Running total: 7 exercises.**

## Next

- [ ] Stepik SQL 63054 — reach 10 completed exercises (target: 19.12.2026)
- [ ] Add the first chart to project 1 (`04_chart.py`, matplotlib, PNG into `output/`)
- [ ] unchaindata wizard camp — 6 SQL Foundations exercises + first 3 Ethereum tasks
- [ ] Kaggle Learn — Pandas + Data Visualization

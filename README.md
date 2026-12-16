# On-chain Analytics

Practice project: on-chain and DeFi data analysis with SQL, Python (pandas) and BI dashboards.

## Why this repo exists

I am building a public portfolio of hands-on data-analysis work in the crypto/on-chain space, using only free tools and public data. The goal is to show, in code and charts, that I can take raw blockchain and DeFi data, clean it, query it and present findings — the way a junior analyst is expected to work.

## Stack

- **SQL** — practice on the Stepik trainer (course 63054): query design, joins, aggregations. On-chain SQL exercises at unchaindata.xyz.
- **Python** — pandas for cleaning and reshaping data; plots via matplotlib/plotly.
- **Data source** — public DeFi data via the DefiLlama API (https://api.llama.fi/protocols) and other open on-chain datasets.
- **Dashboards** — BI layer (DataLens / Metabase / Superset) over the resulting datasets.

## Roadmap

1. SQL fundamentals and query practice (Stepik 63054).
2. On-chain SQL: reading and aggregating real blockchain transactions.
3. Python + pandas: cleaning, joining and describing DeFi protocol metrics.
4. Dashboard: TVL, fees, revenue and volume across top protocols.
5. Written findings: short analytical notes with charts and conclusions.

## Progress log

Progress is tracked in `progress.md` — by completed tasks, not by "courses finished".

## How to run

```bash
# Python environment
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Each analysis lives in its own folder under `projects/` with the question, the data, the code and the result:

```
projects/01_defillama_tvl/
├── README.md          # the question, the method, the findings
├── scripts/           # fetch, analyse, load into SQLite
├── sql/               # the same metrics in SQL
└── output/            # charts
```

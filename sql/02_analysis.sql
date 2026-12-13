-- Project 1, step 4 — the same metrics as projects/01_defillama_tvl/README.md,
-- computed in SQL over the top-20 protocols.
--
-- Load the data first:  python scripts/03_load_sqlite.py
-- Then run this file with:  sqlite3 data/defillama.sqlite < sql/02_analysis.sql
-- (or paste a query into any SQLite client / DBeaver / DataLens)


-- 0. A reusable view: the top 20 protocols by TVL.
DROP VIEW IF EXISTS top20;
CREATE VIEW top20 AS
    SELECT * FROM protocols ORDER BY tvl DESC LIMIT 20;


-- 1. Market concentration: how much of the tracked market do the top 20 hold?
--    Answer: 250,200,602,736 out of 372,989,564,461 = 67.1%
SELECT
    ROUND(SUM(tvl))                       AS top20_tvl,
    (SELECT ROUND(SUM(tvl)) FROM protocols) AS whole_market_tvl,
    ROUND(SUM(tvl) * 100.0 / (SELECT SUM(tvl) FROM protocols), 1) AS share_pct
FROM top20;


-- 2. Concentration inside the top 20: the top 3 alone.
--    Answer: 36.6% of the whole market
SELECT ROUND(SUM(tvl) * 100.0 / (SELECT SUM(tvl) FROM protocols), 1) AS top3_share_pct
FROM (SELECT tvl FROM protocols ORDER BY tvl DESC LIMIT 3);


-- 3. The leader and the largest protocol that is not a centralised exchange.
SELECT
    name,
    category,
    ROUND(tvl) AS tvl,
    ROUND(change_7d, 2) AS change_7d_pct
FROM top20
ORDER BY tvl DESC
LIMIT 1;

SELECT
    name,
    category,
    ROUND(tvl) AS tvl,
    ROUND(change_7d, 2) AS change_7d_pct
FROM top20
WHERE category <> 'CEX'
ORDER BY tvl DESC
LIMIT 1;


-- 4. What is actually inside the "DeFi TVL" headline: split the top 20 by category.
--    Answer: CEX 7 protocols / $165.1 bn = 66.0% of the top-20 TVL
SELECT
    category,
    COUNT(*)                    AS protocols,
    ROUND(SUM(tvl))             AS tvl,
    ROUND(SUM(tvl) * 100.0 / (SELECT SUM(tvl) FROM top20), 1) AS share_pct
FROM top20
GROUP BY category
ORDER BY SUM(tvl) DESC;


-- 5. Direction of the market: how many of the top 20 rose, how many fell.
--    Answer: 17 up / 3 down over 7 days
SELECT
    SUM(CASE WHEN change_7d > 0 THEN 1 ELSE 0 END) AS up_7d,
    SUM(CASE WHEN change_7d < 0 THEN 1 ELSE 0 END) AS down_7d,
    SUM(CASE WHEN change_7d IS NULL THEN 1 ELSE 0 END) AS no_data
FROM top20;


-- 6. Median change per window. ROW_NUMBER + COUNT gives a median without
--    hardcoding the number of rows, which is the usual junior-SQL mistake.
--    Answers: 1h 0.00% | 1d +0.26% | 7d +3.46%
WITH ranked AS (
    SELECT
        change_7d AS value,
        ROW_NUMBER() OVER (ORDER BY change_7d) AS rn,
        COUNT(*)     OVER ()                AS cnt
    FROM top20
    WHERE change_7d IS NOT NULL
)
SELECT '7d' AS window, ROUND(AVG(value), 2) AS median_pct
FROM ranked
WHERE rn IN ((cnt + 1) / 2, (cnt + 2) / 2)
UNION ALL
SELECT '1d', ROUND(AVG(value), 2) FROM (
    SELECT change_1d AS value,
           ROW_NUMBER() OVER (ORDER BY change_1d) AS rn,
           COUNT(*)     OVER ()                AS cnt
    FROM top20
    WHERE change_1d IS NOT NULL
) WHERE rn IN ((cnt + 1) / 2, (cnt + 2) / 2);


-- 7. Best and worst 7-day movers in the top 20.
--    Best: Robinhood +18.25, Sky Lending +14.17, Morpho Blue +7.18
--    Worst: TENET -4.17, Hyperliquid Bridge -2.07, Aave V3 -1.33
SELECT name, ROUND(change_7d, 2) AS change_7d_pct
FROM top20
WHERE change_7d IS NOT NULL
ORDER BY change_7d DESC
LIMIT 3;

SELECT name, ROUND(change_7d, 2) AS change_7d_pct
FROM top20
WHERE change_7d IS NOT NULL
ORDER BY change_7d ASC
LIMIT 3;


-- 8. The interesting fact: the biggest DeFi-native protocol in the top 20 is
--    the only one that did not grow over the week.
SELECT
    name,
    category,
    ROUND(tvl) AS tvl,
    ROUND(change_7d, 2) AS change_7d_pct
FROM top20
WHERE category <> 'CEX'
ORDER BY tvl DESC
LIMIT 5;


-- 9. How many chains does each top protocol run on? (Binance CEX: 46, etc.)
SELECT
    name,
    LENGTH(chains) - LENGTH(REPLACE(chains, ',', '')) + 1 AS chain_count
FROM top20
ORDER BY chain_count DESC
LIMIT 5;

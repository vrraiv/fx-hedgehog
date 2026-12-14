-- 015_manual_policy_rates.sql
-- Hand-entered central bank policy rates (data/manual/policy_rates.csv, read and
-- validated by fx_treasury_risk/data/manual.py).
--
-- `manual_df` is a pandas DataFrame registered on the connection by Python just before
-- this file runs. Each row is one rate decision. The rows are kept as their own table, for
-- the quality check, and appended to raw_observations as source 'manual' with the currency
-- as series_id, so 100_rates_short.sql can treat them like any other rate observation.
-- They are not in the series registry, so no other check or view picks them up.

CREATE OR REPLACE TABLE manual_policy_rates AS
SELECT
    CAST(ccy AS VARCHAR)            AS ccy,
    CAST(effective_date AS DATE)    AS effective_date,
    CAST(rate_pct AS DOUBLE)        AS rate_pct,
    CAST(verified_on AS DATE)       AS verified_on,
    CAST(note AS VARCHAR)           AS note
FROM manual_df;

INSERT INTO raw_observations
SELECT 'manual' AS source, ccy AS series_id, effective_date AS obs_date, rate_pct AS value
FROM manual_policy_rates;

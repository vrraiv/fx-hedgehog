# Data quality report

Generated 2026-12-16 20:24 UTC - overall **WARN**

| check | status | summary |
|---|---|---|
| cache_complete | PASS | all 66 registered series cached |
| schema | PASS | all cached files well-formed |
| staleness | WARN | 3 series stale or lagging |
| reconciliation | PASS | all 20 currency/source pairs within tolerance |
| master_completeness | PASS | 0 NULL cells across 10 currencies; 1 cells filled from BoC/ECB |
| calendar | PASS | no gaps longer than 6 calendar days |
| return_outliers | WARN | 33 daily moves beyond 6 EWMA sigma: 30 confirmed by every other source, 3 by some, 0 by none (review, not necessarily errors) |
| rates_range | PASS | all 11 rate series within [-2.0, 40.0] percent |
| manual_rates | WARN | 1 manual policy-rate entries, 1 in use |

## Details

### cache_complete - **PASS**

all 66 registered series cached

### schema - **PASS**

all cached files well-formed

### staleness - **WARN**

3 series stale or lagging

| series | last_date | retrieved | lag_days | limit_days | level | note |
|---|---|---|---|---|---|---|
| bis:D.IN | 2026-10-19 | 2026-12-16 | 58 | 45 | WARN | covered by manual 6% from 2026-12-04, verified 2026-12-14 |
| statcan:v1446859481 | 2026-09-01 | 2026-12-16 | 106 | 130 | WARN |  |
| statcan:v1446859483 | 2026-09-01 | 2026-12-16 | 106 | 130 | WARN |  |

### reconciliation - **PASS**

all 20 currency/source pairs within tolerance

| ccy | source | n_days | median_abs_bp | p99_abs_bp | max_abs_bp | mean_bp | status | breaches |
|---|---|---|---|---|---|---|---|---|
| AUD | boc | 4143 | 2.32 | 31.6 | 95.8 | -0.81 | PASS |  |
| BRL | boc | 4143 | 4.82 | 55.6 | 132.9 | -1.63 | PASS |  |
| CAD | boc | 4143 | 2.18 | 24.8 | 64.5 | -0.74 | PASS |  |
| CHF | boc | 4143 | 2.46 | 24.6 | 87.7 | -0.91 | PASS |  |
| EUR | boc | 4143 | 1.62 | 23.4 | 82 | -0.24 | PASS |  |
| GBP | boc | 4143 | 1.9 | 30.4 | 68.5 | -0.96 | PASS |  |
| INR | boc | 4142 | 2.66 | 38.6 | 200.4 | -1.48 | PASS |  |
| JPY | boc | 4143 | 3.26 | 28.3 | 183.1 | -0.56 | PASS |  |
| MXN | boc | 4143 | 3.2 | 46.6 | 126.7 | -1.32 | PASS |  |
| SGD | boc | 4143 | 1.97 | 13.8 | 49.1 | -1.33 | PASS |  |
| AUD | ecb | 4184 | 19.43 | 115 | 274.5 | -0.55 | PASS |  |
| BRL | ecb | 4184 | 35.12 | 183.6 | 759.7 | -0.31 | PASS |  |
| CAD | ecb | 4184 | 17.06 | 98.5 | 246.7 | -0.49 | PASS |  |
| CHF | ecb | 4184 | 17.51 | 109.7 | 292.7 | -2.29 | PASS |  |
| EUR | ecb | 4184 | 16.24 | 103.5 | 277.1 | -1.01 | PASS |  |
| GBP | ecb | 4184 | 16.45 | 97.1 | 238 | -1.29 | PASS |  |
| INR | ecb | 4183 | 6.5 | 57.3 | 206.3 | -4.65 | PASS |  |
| JPY | ecb | 4184 | 15.19 | 104.8 | 358.1 | -1.19 | PASS |  |
| MXN | ecb | 4184 | 25.96 | 127.4 | 262.1 | -0.96 | PASS |  |
| SGD | ecb | 4184 | 8.58 | 50.9 | 125.6 | -1.72 | PASS |  |

### master_completeness - **PASS**

0 NULL cells across 10 currencies; 1 cells filled from BoC/ECB

| ccy | n_days | n_null | n_fred | n_boc | n_ecb | null_share |
|---|---|---|---|---|---|---|
| AUD | 4238 | 0 | 4,238 | 0 | 0 | 0 |
| BRL | 4238 | 0 | 4,238 | 0 | 0 | 0 |
| CAD | 4238 | 0 | 4,238 | 0 | 0 | 0 |
| CHF | 4238 | 0 | 4,238 | 0 | 0 | 0 |
| EUR | 4238 | 0 | 4,238 | 0 | 0 | 0 |
| GBP | 4238 | 0 | 4,238 | 0 | 0 | 0 |
| INR | 4238 | 0 | 4,237 | 1 | 0 | 0 |
| JPY | 4238 | 0 | 4,238 | 0 | 0 | 0 |
| MXN | 4238 | 0 | 4,238 | 0 | 0 | 0 |
| SGD | 4238 | 0 | 4,238 | 0 | 0 | 0 |

### calendar - **PASS**

no gaps longer than 6 calendar days

### return_outliers - **WARN**

33 daily moves beyond 6 EWMA sigma: 30 confirmed by every other source, 3 by some, 0 by none (review, not necessarily errors)

| date | ccy | log_return_pct | z | source | confirmed_by | span_days |
|---|---|---|---|---|---|---|
| 2015-01-15 | CHF | 13.02 | 25.3 | fred | 2 of 2 | 1 |
| 2017-05-18 | BRL | -8.67 | -12.6 | fred | 1 of 2 | 1 |
| 2016-06-24 | GBP | -8.17 | -9.1 | fred | 2 of 2 | 1 |
| 2012-09-14 | INR | 3.76 | 8.7 | fred | 2 of 2 | 1 |
| 2025-04-04 | AUD | -4.99 | -8.6 | fred | 2 of 2 | 1 |
| 2026-07-30 | JPY | 2.72 | 8.6 | fred | 1 of 2 | 1 |
| 2026-10-26 | BRL | -7.65 | -8.2 | fred | 2 of 2 | 3 |
| 2013-06-20 | BRL | -4.11 | -7.9 | fred | 2 of 2 | 1 |
| 2014-09-04 | EUR | -1.61 | -7.9 | fred | 2 of 2 | 1 |
| 2026-10-05 | BRL | 4.59 | 7.7 | fred | 2 of 2 | 3 |
| 2011-09-06 | CHF | -8.89 | -7.5 | fred | 2 of 2 | 4 |
| 2025-04-03 | CHF | 2.63 | 7.3 | fred | 2 of 2 | 1 |
| 2021-02-26 | INR | -1.61 | -7.3 | fred | 2 of 2 | 1 |
| 2026-10-13 | INR | 1.51 | 7.1 | fred | 2 of 2 | 4 |
| 2025-01-13 | INR | -0.85 | -7 | fred | 2 of 2 | 3 |
| 2010-04-14 | SGD | 1.37 | 6.9 | fred | 2 of 2 | 1 |
| 2011-10-31 | JPY | -2.93 | -6.8 | fred | 2 of 2 | 3 |
| 2016-11-09 | MXN | -7.01 | -6.6 | fred | 2 of 2 | 1 |
| 2013-06-20 | MXN | -4.06 | -6.6 | fred | 2 of 2 | 1 |
| 2011-08-04 | JPY | -2.75 | -6.6 | fred | 2 of 2 | 1 |
| 2020-11-09 | JPY | -2.16 | -6.5 | fred | 2 of 2 | 3 |
| 2014-09-04 | CHF | -1.52 | -6.3 | fred | 2 of 2 | 1 |
| 2010-01-06 | CAD | 0.37 | 6.3 | fred | 1 of 2 | 1 |
| 2010-01-11 | EUR | 1.24 | 6.3 | fred | 2 of 2 | 3 |
| 2021-06-17 | CHF | -2.06 | -6.3 | fred | 2 of 2 | 1 |

### rates_range - **PASS**

all 11 rate series within [-2.0, 40.0] percent

| source | series_id | ccy | min_pct | max_pct | last_date |
|---|---|---|---|---|---|
| bis | D.AU | AUD | 0.1 | 4.85 | 2026-12-03 |
| bis | D.BR | BRL | 2 | 15 | 2026-12-10 |
| bis | D.CA | CAD | 0.25 | 5 | 2026-12-08 |
| bis | D.CH | CHF | -0.75 | 1.75 | 2026-12-10 |
| bis | D.GB | GBP | 0.1 | 5.25 | 2026-12-09 |
| bis | D.IN | INR | 4 | 8.5 | 2026-10-19 |
| bis | D.JP | JPY | -0.1 | 1.25 | 2026-12-10 |
| bis | D.MX | MXN | 3 | 11.25 | 2026-12-10 |
| bis | D.US | USD | 0.12 | 5.38 | 2026-12-10 |
| bis | D.XM | EUR | 0 | 4.5 | 2026-12-10 |
| ecb | FM.D.U2.EUR.4F.KR.DFR.LEV | EUR | -0.5 | 4 | 2026-12-16 |

### manual_rates - **WARN**

1 manual policy-rate entries, 1 in use

| ccy | effective_date | rate_pct | verified_on | primary_series | primary_last_date | primary_pct | finding |
|---|---|---|---|---|---|---|---|
| INR | 2026-12-04 | 6 | 2026-12-14 | bis:D.IN | 2026-10-19 |  | WARN: in use; the primary has not reached the effective date |

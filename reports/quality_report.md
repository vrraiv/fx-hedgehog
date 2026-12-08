# Data quality report

Generated 2026-12-08 00:44 UTC - overall **FAIL**

| check | status | summary |
|---|---|---|
| cache_complete | PASS | all 66 registered series cached |
| schema | PASS | all cached files well-formed |
| staleness | FAIL | 13 series stale or lagging |
| reconciliation | PASS | all 20 currency/source pairs within tolerance |
| master_completeness | PASS | 0 NULL cells across 10 currencies; 1 cells filled from BoC/ECB |
| calendar | PASS | no gaps longer than 6 calendar days |
| return_outliers | WARN | 33 daily moves beyond 6 EWMA sigma: 30 confirmed by every other source, 3 by some, 0 by none (review, not necessarily errors) |
| rates_range | PASS | all 11 rate series within [-2.0, 40.0] percent |

## Details

### cache_complete - **PASS**

all 66 registered series cached

### schema - **PASS**

all cached files well-formed

### staleness - **FAIL**

13 series stale or lagging

| series | last_date | retrieved | lag_days | limit_days | level |
|---|---|---|---|---|---|
| fred:DEXUSEU | 2026-11-23 | 2026-12-08 | 15 | 14 | FAIL |
| fred:DEXUSUK | 2026-11-23 | 2026-12-08 | 15 | 14 | FAIL |
| fred:DEXCAUS | 2026-11-23 | 2026-12-08 | 15 | 14 | FAIL |
| fred:DEXJPUS | 2026-11-23 | 2026-12-08 | 15 | 14 | FAIL |
| fred:DEXUSAL | 2026-11-23 | 2026-12-08 | 15 | 14 | FAIL |
| fred:DEXSZUS | 2026-11-23 | 2026-12-08 | 15 | 14 | FAIL |
| fred:DEXMXUS | 2026-11-23 | 2026-12-08 | 15 | 14 | FAIL |
| fred:DEXBZUS | 2026-11-23 | 2026-12-08 | 15 | 14 | FAIL |
| fred:DEXINUS | 2026-11-23 | 2026-12-08 | 15 | 14 | FAIL |
| fred:DEXSIUS | 2026-11-23 | 2026-12-08 | 15 | 14 | FAIL |
| bis:D.IN | 2026-10-19 | 2026-12-08 | 50 | 45 | FAIL |
| statcan:v1446859481 | 2026-09-01 | 2026-12-08 | 98 | 130 | WARN |
| statcan:v1446859483 | 2026-09-01 | 2026-12-08 | 98 | 130 | WARN |

### reconciliation - **PASS**

all 20 currency/source pairs within tolerance

| ccy | source | n_days | median_abs_bp | p99_abs_bp | max_abs_bp | mean_bp | status | breaches |
|---|---|---|---|---|---|---|---|---|
| AUD | boc | 4130 | 2.3 | 31.6 | 95.8 | -0.82 | PASS |  |
| BRL | boc | 4130 | 4.81 | 55.6 | 132.9 | -1.61 | PASS |  |
| CAD | boc | 4130 | 2.17 | 24.8 | 64.5 | -0.74 | PASS |  |
| CHF | boc | 4130 | 2.45 | 24.6 | 87.7 | -0.91 | PASS |  |
| EUR | boc | 4130 | 1.62 | 23.5 | 82 | -0.24 | PASS |  |
| GBP | boc | 4130 | 1.88 | 30.4 | 68.5 | -0.96 | PASS |  |
| INR | boc | 4129 | 2.66 | 38.6 | 200.4 | -1.48 | PASS |  |
| JPY | boc | 4130 | 3.26 | 28.3 | 183.1 | -0.56 | PASS |  |
| MXN | boc | 4130 | 3.2 | 46.6 | 126.7 | -1.32 | PASS |  |
| SGD | boc | 4130 | 1.97 | 13.8 | 49.1 | -1.33 | PASS |  |
| AUD | ecb | 4171 | 19.43 | 115 | 274.5 | -0.56 | PASS |  |
| BRL | ecb | 4171 | 35.13 | 183.8 | 759.7 | -0.29 | PASS |  |
| CAD | ecb | 4171 | 17.09 | 98.5 | 246.7 | -0.49 | PASS |  |
| CHF | ecb | 4171 | 17.51 | 109.7 | 292.7 | -2.32 | PASS |  |
| EUR | ecb | 4171 | 16.22 | 103.6 | 277.1 | -1.03 | PASS |  |
| GBP | ecb | 4171 | 16.46 | 97.1 | 238 | -1.3 | PASS |  |
| INR | ecb | 4170 | 6.53 | 57.3 | 206.3 | -4.65 | PASS |  |
| JPY | ecb | 4171 | 15.19 | 104.9 | 358.1 | -1.2 | PASS |  |
| MXN | ecb | 4171 | 25.98 | 127.4 | 262.1 | -1 | PASS |  |
| SGD | ecb | 4171 | 8.59 | 50.9 | 125.6 | -1.73 | PASS |  |

### master_completeness - **PASS**

0 NULL cells across 10 currencies; 1 cells filled from BoC/ECB

| ccy | n_days | n_null | n_fred | n_boc | n_ecb | null_share |
|---|---|---|---|---|---|---|
| AUD | 4225 | 0 | 4,225 | 0 | 0 | 0 |
| BRL | 4225 | 0 | 4,225 | 0 | 0 | 0 |
| CAD | 4225 | 0 | 4,225 | 0 | 0 | 0 |
| CHF | 4225 | 0 | 4,225 | 0 | 0 | 0 |
| EUR | 4225 | 0 | 4,225 | 0 | 0 | 0 |
| GBP | 4225 | 0 | 4,225 | 0 | 0 | 0 |
| INR | 4225 | 0 | 4,224 | 1 | 0 | 0 |
| JPY | 4225 | 0 | 4,225 | 0 | 0 | 0 |
| MXN | 4225 | 0 | 4,225 | 0 | 0 | 0 |
| SGD | 4225 | 0 | 4,225 | 0 | 0 | 0 |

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
| bis | D.AU | AUD | 0.1 | 4.85 | 2026-11-26 |
| bis | D.BR | BRL | 2 | 15 | 2026-12-01 |
| bis | D.CA | CAD | 0.25 | 5 | 2026-11-30 |
| bis | D.CH | CHF | -0.75 | 1.75 | 2026-12-01 |
| bis | D.GB | GBP | 0.1 | 5.25 | 2026-11-30 |
| bis | D.IN | INR | 4 | 8.5 | 2026-10-19 |
| bis | D.JP | JPY | -0.1 | 1.25 | 2026-12-01 |
| bis | D.MX | MXN | 3 | 11.25 | 2026-12-01 |
| bis | D.US | USD | 0.12 | 5.38 | 2026-11-30 |
| bis | D.XM | EUR | 0 | 4.5 | 2026-12-01 |
| ecb | FM.D.U2.EUR.4F.KR.DFR.LEV | EUR | -0.5 | 4 | 2026-12-08 |

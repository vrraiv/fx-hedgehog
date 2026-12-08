# Alerts

Generated 2026-12-08 00:44 UTC

1 FAIL, 1 WARN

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

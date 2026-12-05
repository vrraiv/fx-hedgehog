# Hedge recommendation as of 2026-11-23

## Setup

Exposure input: calendar_ar1 median forecast, averaged over the trading days of 2026-12. Risk model: Student-t with EWMA(0.94) covariance at 21 days / 99%. Forwards: 30-day tenor priced by CIP.

## Headline

| quantity | value |
|---|---|
| unhedged ES (USD m) | 14.38 |
| ES budget (USD m) | 4 |
| residual ES with recommended hedges (USD m) | 4 |
| expected carry cost per year (USD m) | -0.62 |
| spread cost per year (USD m) | 0.35 |
| tail index nu | 5.15 |
| budget binding | yes |

## Recommended hedge ratios by currency

| ccy | exposure (currency units) | exposure (USD m) | hedge ratio | forward notional (USD m) | carry (% / yr, + = cost) | spread (bp) | rate source | proxy rate |
|---|---|---|---|---|---|---|---|---|
| EUR | 44,531,473 | 48.51 | 1 | -48.51 | -1.39 | 0.5 | ecb:FM.D.U2.EUR.4F.KR.DFR.LEV | no |
| GBP | 29,999,792 | 39.07 | 1 | -39.07 | 0.07 | 0.7 | bis:D.GB | no |
| CAD | 36,339,391 | 25.29 | 1 | -25.29 | -1.43 | 0.7 | bis:D.CA | no |
| JPY | 3,120,693,651 | 19.59 | 1 | -19.59 | -2.66 | 0.6 | bis:D.JP | no |
| AUD | 19,930,076 | 13.2 | 1 | -13.2 | 0.92 | 0.9 | bis:D.AU | no |
| CHF | 19,372,168 | 22.99 | 1 | -22.99 | -3.93 | 0.8 | bis:D.CH | no |
| MXN | 501,120,424 | 26.16 | 0.62 | -16.24 | 2.4 | 3 | bis:D.MX | no |
| BRL | 168,796,724 | 28.2 | 0.47 | -13.4 | 9.71 | 8 | bis:D.BR | no |
| INR | 3,035,579,155 | 32.67 | 0 | 0 | 1.56 | 6 | bis:D.IN | no |
| SGD | 18,755,058 | 14.52 | 1 | -14.52 | 0 | 1.5 | proxy:USD:D.US | yes |

## Reference policies at today's exposures

| policy | residual ES (USD m) | expected cost (USD m / yr, + = cost) |
|---|---|---|
| unhedged | 14.38 | 0 |
| legacy 50% | 7.9 | 1.06 |
| full hedge | 0 | 2.34 |
| optimizer | 4 | -0.27 |

## Frontier (every other point)

| ES budget (USD m) | residual ES (USD m) | expected cost (USD m / yr, + = cost) | mean hedge ratio |
|---|---|---|---|
| 0 | 0 | 2.34 | 1 |
| 0.99 | 0.99 | 1.65 | 0.94 |
| 1.98 | 1.98 | 0.96 | 0.88 |
| 2.97 | 2.97 | 0.3 | 0.85 |
| 3.97 | 3.97 | -0.27 | 0.82 |
| 4.96 | 4.96 | -0.8 | 0.8 |
| 5.95 | 5.95 | -1.32 | 0.77 |
| 6.94 | 6.94 | -1.83 | 0.74 |
| 7.93 | 7.93 | -2.21 | 0.66 |
| 8.92 | 8.92 | -2.33 | 0.47 |
| 9.91 | 9.91 | -2.37 | 0.4 |
| 10.91 | 9.91 | -2.37 | 0.4 |
| 11.9 | 9.91 | -2.37 | 0.4 |
| 12.89 | 9.91 | -2.37 | 0.4 |
| 13.88 | 9.91 | -2.37 | 0.4 |

## Figure

![frontier](figures/hedge_frontier.png)

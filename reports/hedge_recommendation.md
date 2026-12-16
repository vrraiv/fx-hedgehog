# Hedge recommendation as of 2026-12-11

## Setup

Exposure input: calendar_ar1 median forecast, averaged over the trading days of 2027-01. Risk model: Student-t with EWMA(0.94) covariance at 21 days / 99%. Forwards: 30-day tenor priced by CIP.

## Headline

| quantity | value |
|---|---|
| unhedged ES (USD m) | 10.86 |
| ES budget (USD m) | 4 |
| residual ES with recommended hedges (USD m) | 4 |
| expected carry cost per year (USD m) | -1.3 |
| spread cost per year (USD m) | 0.24 |
| tail index nu | 5.47 |
| budget binding | yes |

## Recommended hedge ratios by currency

| ccy | exposure (currency units) | exposure (USD m) | hedge ratio | forward notional (USD m) | carry (% / yr, + = cost) | spread (bp) | rate source | proxy rate |
|---|---|---|---|---|---|---|---|---|
| EUR | 38,957,617 | 42.04 | 1 | -42.04 | -1.64 | 0.5 | ecb:FM.D.U2.EUR.4F.KR.DFR.LEV | no |
| GBP | 25,943,514 | 33.51 | 1 | -33.51 | -0.18 | 0.7 | bis:D.GB | no |
| CAD | 32,062,767 | 22.32 | 1 | -22.32 | -1.68 | 0.7 | bis:D.CA | no |
| JPY | 2,560,376,227 | 15.87 | 1 | -15.87 | -2.91 | 0.6 | bis:D.JP | no |
| AUD | 16,293,134 | 10.64 | 1 | -10.64 | 0.67 | 0.9 | bis:D.AU | no |
| CHF | 15,681,713 | 18.2 | 1 | -18.2 | -4.18 | 0.8 | bis:D.CH | no |
| MXN | 400,303,948 | 20.18 | 0.11 | -2.28 | 2.14 | 3 | bis:D.MX | no |
| BRL | 138,351,249 | 24.15 | 0.41 | -9.82 | 9.46 | 8 | bis:D.BR | no |
| INR | 2,524,452,371 | 27.34 | 0 | 0 | 1.81 | 6 | manual:INR | no |
| SGD | 15,518,841 | 11.97 | 1 | -11.97 | 0 | 1.5 | proxy:USD:D.US | yes |

## Reference policies at today's exposures

| policy | residual ES (USD m) | expected cost (USD m / yr, + = cost) |
|---|---|---|
| unhedged | 10.86 | 0 |
| legacy 50% | 4.2 | 1.02 |
| full hedge | 0 | 1.58 |
| optimizer | 4 | -1.06 |

## Frontier (every other point)

| ES budget (USD m) | residual ES (USD m) | expected cost (USD m / yr, + = cost) | mean hedge ratio |
|---|---|---|---|
| 0 | 0 | 1.58 | 1 |
| 0.75 | 0.75 | 1.01 | 0.94 |
| 1.5 | 1.5 | 0.44 | 0.88 |
| 2.25 | 2.25 | -0.11 | 0.83 |
| 3 | 3 | -0.55 | 0.81 |
| 3.75 | 3.75 | -0.96 | 0.78 |
| 4.49 | 4.49 | -1.34 | 0.76 |
| 5.24 | 5.24 | -1.72 | 0.73 |
| 5.99 | 5.99 | -2.1 | 0.71 |
| 6.74 | 6.74 | -2.25 | 0.5 |
| 7.49 | 6.74 | -2.25 | 0.5 |
| 8.24 | 6.74 | -2.25 | 0.5 |
| 8.99 | 6.74 | -2.25 | 0.5 |
| 9.74 | 6.74 | -2.25 | 0.5 |
| 10.49 | 6.74 | -2.25 | 0.5 |

## Figure

![frontier](figures/hedge_frontier.png)

# Exposure forecast evaluation

## Setup

140 monthly origins from 2014-12-31 to 2026-07-31, horizons 1-63 trading days, training window 750 days. Pinball loss is averaged over the 2.5/10/25/50/75/90/97.5 quantiles and scaled by the mean actual. Coverage is the share of actuals inside the central 50/80/95% intervals. Skill is 1 - pinball / pinball of the seasonal naive.

## By horizon, averaged over currencies

| model | horizon (days) | pinball loss, % of exposure | median abs. error, % | 50% interval coverage | 80% interval coverage | 95% interval coverage | skill vs naive |
|---|---|---|---|---|---|---|---|
| calendar regression, AR(1) errors | 1 | 2.76 | 9.86 | 0.42 | 0.71 | 0.87 | 0.26 |
| calendar regression, AR(1) errors | 5 | 1.62 | 5.59 | 0.39 | 0.68 | 0.86 | 0.5 |
| calendar regression, AR(1) errors | 10 | 1.63 | 5.61 | 0.37 | 0.66 | 0.84 | 0.46 |
| calendar regression, AR(1) errors | 21 | 2.23 | 7.61 | 0.41 | 0.68 | 0.85 | 0.64 |
| calendar regression, AR(1) errors | 42 | 2.44 | 8.51 | 0.4 | 0.7 | 0.86 | 0.59 |
| calendar regression, AR(1) errors | 63 | 2.24 | 7.74 | 0.4 | 0.69 | 0.84 | 0.62 |
| seasonal naive | 1 | 3.56 | 10.39 | 0.51 | 0.79 | 0.92 | 0 |
| seasonal naive | 5 | 3.27 | 9.87 | 0.5 | 0.81 | 0.94 | 0 |
| seasonal naive | 10 | 3.04 | 9.25 | 0.51 | 0.84 | 0.95 | 0 |
| seasonal naive | 21 | 7.04 | 24.07 | 0.39 | 0.67 | 0.92 | 0 |
| seasonal naive | 42 | 6.64 | 23.92 | 0.35 | 0.69 | 0.91 | 0 |
| seasonal naive | 63 | 6.82 | 24.67 | 0.41 | 0.73 | 0.91 | 0 |

## At 21 days, by currency

| ccy | model | pinball loss, % of exposure | median abs. error, % | 50% interval coverage | 80% interval coverage | 95% interval coverage | skill vs naive |
|---|---|---|---|---|---|---|---|
| AUD | calendar regression, AR(1) errors | 2.07 | 7.3 | 0.43 | 0.71 | 0.86 | 0.66 |
| AUD | seasonal naive | 6.03 | 20.89 | 0.39 | 0.72 | 0.92 | 0 |
| BRL | calendar regression, AR(1) errors | 1.77 | 6.29 | 0.39 | 0.66 | 0.84 | 0.52 |
| BRL | seasonal naive | 3.72 | 13.05 | 0.41 | 0.71 | 0.95 | 0 |
| CAD | calendar regression, AR(1) errors | 2.71 | 9.11 | 0.46 | 0.73 | 0.89 | 0.77 |
| CAD | seasonal naive | 11.56 | 40.11 | 0.34 | 0.59 | 0.89 | 0 |
| CHF | calendar regression, AR(1) errors | 2 | 7 | 0.37 | 0.64 | 0.83 | 0.62 |
| CHF | seasonal naive | 5.3 | 17.43 | 0.41 | 0.7 | 0.91 | 0 |
| EUR | calendar regression, AR(1) errors | 3 | 10.03 | 0.4 | 0.66 | 0.85 | 0.77 |
| EUR | seasonal naive | 13.29 | 44.92 | 0.33 | 0.56 | 0.88 | 0 |
| GBP | calendar regression, AR(1) errors | 2.98 | 9.92 | 0.4 | 0.67 | 0.82 | 0.75 |
| GBP | seasonal naive | 12.09 | 40.79 | 0.32 | 0.58 | 0.89 | 0 |
| INR | calendar regression, AR(1) errors | 1.68 | 5.8 | 0.41 | 0.71 | 0.88 | 0.52 |
| INR | seasonal naive | 3.5 | 12.19 | 0.46 | 0.75 | 0.95 | 0 |
| JPY | calendar regression, AR(1) errors | 2.03 | 7.04 | 0.36 | 0.68 | 0.85 | 0.58 |
| JPY | seasonal naive | 4.82 | 16.7 | 0.39 | 0.68 | 0.93 | 0 |
| MXN | calendar regression, AR(1) errors | 1.94 | 6.61 | 0.4 | 0.66 | 0.85 | 0.59 |
| MXN | seasonal naive | 4.72 | 16.09 | 0.39 | 0.69 | 0.93 | 0 |
| SGD | calendar regression, AR(1) errors | 2.1 | 7.03 | 0.46 | 0.71 | 0.85 | 0.61 |
| SGD | seasonal naive | 5.37 | 18.56 | 0.43 | 0.76 | 0.92 | 0 |

## Latest 21-day-ahead forecast of net exposure (currency units), calendar model

| ccy | target date | 2.5% | median | 97.5% |
|---|---|---|---|---|
| EUR | 2026-12-22 | 33,333,411 | 47,108,813 | 65,585,201 |
| GBP | 2026-12-22 | 23,248,735 | 31,874,788 | 43,755,038 |
| CAD | 2026-12-22 | 30,542,731 | 42,071,023 | 54,968,301 |
| JPY | 2026-12-22 | 3,399,717,558 | 3,825,602,047 | 4,259,846,977 |
| AUD | 2026-12-22 | 20,692,835 | 24,184,321 | 27,756,589 |
| CHF | 2026-12-22 | 18,015,932 | 20,208,452 | 22,676,225 |
| MXN | 2026-12-22 | 514,376,417 | 583,103,984 | 646,979,135 |
| BRL | 2026-12-22 | 167,543,690 | 179,768,246 | 193,732,544 |
| INR | 2026-12-22 | 3,031,927,205 | 3,272,032,533 | 3,509,815,192 |
| SGD | 2026-12-22 | 19,946,185 | 22,850,238 | 25,823,646 |

## Figures

![calibration](figures/forecast_calibration.png)

![pinball](figures/forecast_pinball.png)

![example](figures/forecast_example.png)

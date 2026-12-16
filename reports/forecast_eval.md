# Exposure forecast evaluation

## Setup

141 monthly origins from 2014-12-31 to 2026-08-31, horizons 1-63 trading days, training window 750 days. Pinball loss is averaged over the 2.5/10/25/50/75/90/97.5 quantiles and scaled by the mean actual. Coverage is the share of actuals inside the central 50/80/95% intervals. Skill is 1 - pinball / pinball of the seasonal naive.

## By horizon, averaged over currencies

| model | horizon (days) | pinball loss, % of exposure | median abs. error, % | 50% interval coverage | 80% interval coverage | 95% interval coverage | skill vs naive |
|---|---|---|---|---|---|---|---|
| calendar regression, AR(1) errors | 1 | 2.74 | 9.78 | 0.43 | 0.71 | 0.87 | 0.26 |
| calendar regression, AR(1) errors | 5 | 1.61 | 5.56 | 0.39 | 0.68 | 0.86 | 0.5 |
| calendar regression, AR(1) errors | 10 | 1.62 | 5.56 | 0.37 | 0.66 | 0.84 | 0.47 |
| calendar regression, AR(1) errors | 21 | 2.22 | 7.59 | 0.41 | 0.68 | 0.85 | 0.64 |
| calendar regression, AR(1) errors | 42 | 2.44 | 8.5 | 0.41 | 0.7 | 0.86 | 0.59 |
| calendar regression, AR(1) errors | 63 | 2.23 | 7.72 | 0.4 | 0.69 | 0.84 | 0.62 |
| seasonal naive | 1 | 3.53 | 10.3 | 0.51 | 0.8 | 0.92 | 0 |
| seasonal naive | 5 | 3.25 | 9.82 | 0.5 | 0.81 | 0.94 | 0 |
| seasonal naive | 10 | 3.03 | 9.21 | 0.51 | 0.84 | 0.95 | 0 |
| seasonal naive | 21 | 7.01 | 23.98 | 0.38 | 0.67 | 0.92 | 0 |
| seasonal naive | 42 | 6.64 | 23.88 | 0.35 | 0.69 | 0.91 | 0 |
| seasonal naive | 63 | 6.79 | 24.47 | 0.41 | 0.73 | 0.91 | 0 |

## At 21 days, by currency

| ccy | model | pinball loss, % of exposure | median abs. error, % | 50% interval coverage | 80% interval coverage | 95% interval coverage | skill vs naive |
|---|---|---|---|---|---|---|---|
| AUD | calendar regression, AR(1) errors | 2.06 | 7.26 | 0.43 | 0.71 | 0.86 | 0.66 |
| AUD | seasonal naive | 6 | 20.8 | 0.38 | 0.72 | 0.92 | 0 |
| BRL | calendar regression, AR(1) errors | 1.76 | 6.25 | 0.38 | 0.67 | 0.84 | 0.52 |
| BRL | seasonal naive | 3.7 | 13.01 | 0.4 | 0.71 | 0.95 | 0 |
| CAD | calendar regression, AR(1) errors | 2.7 | 9.07 | 0.46 | 0.73 | 0.89 | 0.77 |
| CAD | seasonal naive | 11.54 | 40 | 0.34 | 0.58 | 0.89 | 0 |
| CHF | calendar regression, AR(1) errors | 1.99 | 6.95 | 0.38 | 0.65 | 0.83 | 0.62 |
| CHF | seasonal naive | 5.3 | 17.45 | 0.4 | 0.69 | 0.92 | 0 |
| EUR | calendar regression, AR(1) errors | 3 | 10.08 | 0.4 | 0.66 | 0.85 | 0.77 |
| EUR | seasonal naive | 13.24 | 44.7 | 0.33 | 0.57 | 0.88 | 0 |
| GBP | calendar regression, AR(1) errors | 2.99 | 9.97 | 0.4 | 0.67 | 0.82 | 0.75 |
| GBP | seasonal naive | 12.04 | 40.56 | 0.32 | 0.58 | 0.89 | 0 |
| INR | calendar regression, AR(1) errors | 1.67 | 5.77 | 0.4 | 0.71 | 0.88 | 0.52 |
| INR | seasonal naive | 3.47 | 12.07 | 0.46 | 0.75 | 0.95 | 0 |
| JPY | calendar regression, AR(1) errors | 2.02 | 7.03 | 0.36 | 0.68 | 0.85 | 0.58 |
| JPY | seasonal naive | 4.81 | 16.69 | 0.38 | 0.68 | 0.93 | 0 |
| MXN | calendar regression, AR(1) errors | 1.93 | 6.58 | 0.4 | 0.66 | 0.85 | 0.59 |
| MXN | seasonal naive | 4.7 | 16.02 | 0.39 | 0.69 | 0.93 | 0 |
| SGD | calendar regression, AR(1) errors | 2.09 | 6.99 | 0.47 | 0.72 | 0.85 | 0.61 |
| SGD | seasonal naive | 5.35 | 18.46 | 0.43 | 0.76 | 0.92 | 0 |

## Latest 21-day-ahead forecast of net exposure (currency units), calendar model

| ccy | target date | 2.5% | median | 97.5% |
|---|---|---|---|---|
| EUR | 2027-01-11 | 26,890,772 | 37,864,227 | 52,454,704 |
| GBP | 2027-01-11 | 18,393,835 | 25,092,592 | 34,437,723 |
| CAD | 2027-01-11 | 27,138,774 | 37,156,933 | 48,569,512 |
| JPY | 2027-01-11 | 2,867,786,582 | 3,223,928,134 | 3,581,817,086 |
| AUD | 2027-01-11 | 17,324,487 | 20,214,061 | 23,189,956 |
| CHF | 2027-01-11 | 13,201,869 | 14,816,295 | 16,584,073 |
| MXN | 2027-01-11 | 419,990,601 | 475,599,902 | 527,928,380 |
| BRL | 2027-01-11 | 147,752,202 | 158,582,548 | 170,810,942 |
| INR | 2027-01-11 | 2,719,952,682 | 2,928,176,532 | 3,142,248,880 |
| SGD | 2027-01-11 | 16,866,478 | 19,341,758 | 21,844,667 |

## Figures

![calibration](figures/forecast_calibration.png)

![pinball](figures/forecast_pinball.png)

![example](figures/forecast_example.png)

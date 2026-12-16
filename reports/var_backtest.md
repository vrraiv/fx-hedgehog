# VaR / ES model selection and coverage backtest

## Model selection, 2012-2014

| method | usable by the optimizer | days | exceptions | FZ0 score, 2012-2014 | DM statistic vs selected | DM p vs selected | selected | FZ0 score, 2015 on |
|---|---|---|---|---|---|---|---|---|
| Student-t, EWMA 0.94 | yes | 752 | 10 | 14.2254 |  |  | yes | 14.5535 |
| Student-t, GARCH(1,1) volatilities | yes | 752 | 6 | 14.2331 | 0.30 | 0.77 | no | 14.5387 |
| normal, sample covariance | yes | 752 | 3 | 14.2569 | 0.41 | 0.68 | no | 14.6362 |
| Student-t, EWMA 0.97 | yes | 752 | 6 | 14.2640 | 1.83 | 0.07 | no | 14.5317 |
| historical simulation | no | 752 | 3 | 14.3228 | 0.95 | 0.34 | no | 14.5787 |
| normal, EWMA 0.94 | yes | 752 | 14 | 14.3665 | 1.54 | 0.12 | no | 14.6421 |

One-day horizon at 99%, 2012-01 to 2014-12, scored with the FZ0 joint VaR/ES loss (lower is better). The selected model has the lowest mean score among the models the optimizer can use; the Diebold-Mariano p-value says whether another model's score is distinguishable from it. GARCH: 1780 univariate fits, 0 did not converge (those keep the previous month's parameters).

## Coverage tests, 2015 onward

| basis | method | confidence | from | to | days | exceptions | expected | back-to-back | Kupiec p | Christoffersen p | conditional coverage p | traffic light | Z1 | Z1 p | Z2 | Z2 p | FZ0 score | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| net | historical simulation | 0.95 | 2015-01-02 | 2026-12-11 | 2985 | 137 | 149.25 | 18 | 0.3 | 0 | 0 | n/a | 0.01 | 0.4 | -0.08 | 0.84 | 14.14 | FAIL |
| net | historical simulation | 0.99 | 2015-01-02 | 2026-12-11 | 2985 | 29 | 29.85 | 5 | 0.88 | 0 | 0 | green | -0.02 | 0.63 | -0.04 | 0.57 | 14.58 | FAIL |
| net | normal, sample covariance | 0.95 | 2015-01-02 | 2026-12-11 | 2985 | 128 | 149.25 | 17 | 0.07 | 0 | 0 | n/a | 0.14 | 0 | -0.03 | 0.63 | 14.15 | FAIL |
| net | normal, sample covariance | 0.99 | 2015-01-02 | 2026-12-11 | 2985 | 41 | 29.85 | 8 | 0.05 | 0 | 0 | green | 0.2 | 0 | 0.65 | 0 | 14.64 | FAIL |
| net | normal, EWMA 0.94 | 0.95 | 2015-01-02 | 2026-12-11 | 2985 | 156 | 149.25 | 16 | 0.57 | 0.01 | 0.03 | n/a | 0.14 | 0 | 0.19 | 0.01 | 14.12 | FAIL |
| net | normal, EWMA 0.94 | 0.99 | 2015-01-02 | 2026-12-11 | 2985 | 50 | 29.85 | 4 | 0 | 0.01 | 0 | green | 0.2 | 0 | 1.01 | 0 | 14.64 | FAIL |
| net | Student-t, EWMA 0.94 | 0.95 | 2015-01-02 | 2026-12-11 | 2985 | 171 | 149.25 | 18 | 0.07 | 0.01 | 0.01 | n/a | 0.03 | 0.17 | 0.18 | 0.03 | 14.11 | FAIL |
| net | Student-t, EWMA 0.94 | 0.99 | 2015-01-02 | 2026-12-11 | 2985 | 32 | 29.85 | 3 | 0.7 | 0 | 0.02 | green | 0.08 | 0.07 | 0.16 | 0.2 | 14.55 | FAIL |
| net | Student-t, EWMA 0.97 | 0.95 | 2015-01-02 | 2026-12-11 | 2985 | 167 | 149.25 | 19 | 0.14 | 0 | 0 | n/a | 0 | 0.46 | 0.12 | 0.1 | 14.1 | FAIL |
| net | Student-t, EWMA 0.97 | 0.99 | 2015-01-02 | 2026-12-11 | 2985 | 37 | 29.85 | 3 | 0.2 | 0.01 | 0.02 | green | 0 | 0.42 | 0.24 | 0.1 | 14.53 | FAIL |
| net | Student-t, GARCH(1,1) volatilities | 0.95 | 2015-01-02 | 2026-12-11 | 2985 | 161 | 149.25 | 18 | 0.33 | 0 | 0.01 | n/a | -0.01 | 0.61 | 0.07 | 0.2 | 14.1 | FAIL |
| net | Student-t, GARCH(1,1) volatilities | 0.99 | 2015-01-02 | 2026-12-11 | 2985 | 29 | 29.85 | 2 | 0.88 | 0.03 | 0.1 | green | 0.05 | 0.17 | 0.02 | 0.43 | 14.54 | FAIL |

## Reading the table

One-day horizon, daily, exposure held at the previous close. Back-to-back counts exceptions on the day after another exception. Z1/Z2 are in losses: positive means realised tail losses exceeded the forecast ES. Verdict is PASS when Kupiec, Christoffersen, conditional coverage and Z2 all have p >= 0.05.

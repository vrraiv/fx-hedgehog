# Risk tables as of 2026-11-23

## Exposures by currency

| ccy | net (USD m) | net of hedges (USD m) |
|---|---|---|
| AUD | 15.39 | 8.64 |
| BRL | 29.88 | 21.8 |
| CAD | 33.39 | 23.66 |
| CHF | 20.13 | 13.01 |
| EUR | 56.66 | 45.19 |
| GBP | 43.52 | 33.82 |
| INR | 33.64 | 33.64 |
| JPY | 24.52 | 13.46 |
| MXN | 29.4 | 29.4 |
| SGD | 17.29 | 9.43 |

## VaR / ES, net exposure (USD m)

| method | ES 1d 95% | ES 1d 99% | ES 10d 95% | ES 10d 99% | ES 21d 95% | ES 21d 99% | VaR 1d 95% | VaR 1d 99% | VaR 10d 95% | VaR 10d 99% | VaR 21d 95% | VaR 21d 99% |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| historical simulation | 2.21 | 3.02 | 5.72 | 6.95 | 8.08 | 9.35 | 1.59 | 2.64 | 4.87 | 6.32 | 6.85 | 8.79 |
| Monte Carlo, t copula, EWMA 0.94 | 2.23 | 3.41 | 6.61 | 8.99 | 9.43 | 12.24 | 1.58 | 2.57 | 5.07 | 7.6 | 7.42 | 10.75 |
| Monte Carlo, t copula, EWMA 0.97 | 2.14 | 3.27 | 6.32 | 8.62 | 9.04 | 11.74 | 1.5 | 2.47 | 4.85 | 7.24 | 7.16 | 10.31 |
| normal, EWMA 0.94 | 2.1 | 2.72 | 6.65 | 8.59 | 9.64 | 12.45 | 1.68 | 2.37 | 5.3 | 7.5 | 7.68 | 10.87 |
| normal, EWMA 0.97 | 2.01 | 2.6 | 6.37 | 8.23 | 9.23 | 11.92 | 1.61 | 2.27 | 5.08 | 7.18 | 7.36 | 10.41 |
| normal, Ledoit-Wolf | 2.14 | 2.77 | 6.78 | 8.76 | 9.83 | 12.7 | 1.71 | 2.42 | 5.41 | 7.65 | 7.84 | 11.08 |
| normal, sample covariance | 2.16 | 2.79 | 6.82 | 8.81 | 9.88 | 12.77 | 1.72 | 2.43 | 5.44 | 7.69 | 7.88 | 11.15 |
| Student-t, EWMA 0.94 | 2.28 | 3.49 | 7.21 | 11.04 | 10.44 | 16 | 1.6 | 2.65 | 5.05 | 8.38 | 7.31 | 12.15 |
| Student-t, EWMA 0.97 | 2.18 | 3.34 | 6.9 | 10.57 | 10 | 15.32 | 1.53 | 2.54 | 4.83 | 8.03 | 7 | 11.63 |
| Student-t, Ledoit-Wolf | 2.32 | 3.56 | 7.35 | 11.26 | 10.65 | 16.32 | 1.63 | 2.7 | 5.15 | 8.55 | 7.46 | 12.39 |
| Student-t, sample covariance | 2.34 | 3.58 | 7.39 | 11.32 | 10.71 | 16.41 | 1.64 | 2.72 | 5.17 | 8.6 | 7.5 | 12.46 |

## VaR / ES, net of hedges exposure (USD m)

| method | ES 1d 95% | ES 1d 99% | ES 10d 95% | ES 10d 99% | ES 21d 95% | ES 21d 99% | VaR 1d 95% | VaR 1d 99% | VaR 10d 95% | VaR 10d 99% | VaR 21d 95% | VaR 21d 99% |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| historical simulation | 1.67 | 2.27 | 4.32 | 5.23 | 6.07 | 6.87 | 1.21 | 2.04 | 3.62 | 4.76 | 5.23 | 6.51 |
| Monte Carlo, t copula, EWMA 0.94 | 1.69 | 2.61 | 5.01 | 6.81 | 7.15 | 9.32 | 1.19 | 1.96 | 3.83 | 5.73 | 5.64 | 8.1 |
| Monte Carlo, t copula, EWMA 0.97 | 1.62 | 2.49 | 4.78 | 6.51 | 6.84 | 8.94 | 1.14 | 1.86 | 3.66 | 5.46 | 5.42 | 7.8 |
| normal, EWMA 0.94 | 1.59 | 2.06 | 5.04 | 6.51 | 7.3 | 9.43 | 1.27 | 1.8 | 4.02 | 5.68 | 5.82 | 8.23 |
| normal, EWMA 0.97 | 1.52 | 1.97 | 4.81 | 6.22 | 6.97 | 9.01 | 1.21 | 1.72 | 3.84 | 5.43 | 5.56 | 7.86 |
| normal, Ledoit-Wolf | 1.61 | 2.08 | 5.08 | 6.57 | 7.37 | 9.52 | 1.28 | 1.81 | 4.05 | 5.73 | 5.88 | 8.31 |
| normal, sample covariance | 1.62 | 2.09 | 5.11 | 6.6 | 7.41 | 9.57 | 1.29 | 1.82 | 4.08 | 5.76 | 5.91 | 8.35 |
| Student-t, EWMA 0.94 | 1.73 | 2.64 | 5.46 | 8.36 | 7.91 | 12.11 | 1.21 | 2.01 | 3.82 | 6.35 | 5.54 | 9.2 |
| Student-t, EWMA 0.97 | 1.65 | 2.52 | 5.21 | 7.98 | 7.55 | 11.57 | 1.16 | 1.92 | 3.65 | 6.07 | 5.29 | 8.79 |
| Student-t, Ledoit-Wolf | 1.74 | 2.67 | 5.51 | 8.43 | 7.98 | 12.22 | 1.22 | 2.03 | 3.86 | 6.41 | 5.59 | 9.29 |
| Student-t, sample covariance | 1.75 | 2.68 | 5.54 | 8.48 | 8.02 | 12.29 | 1.23 | 2.04 | 3.88 | 6.44 | 5.62 | 9.34 |

## Stress, net exposure

| scenario | kind | window | others propagated | largest move | largest implied moves | P&L (USD m) | note |
|---|---|---|---|---|---|---|---|
| CHF floor removed, Jan 2015 | historical | 2015-01-14 to 2015-01-16 | no | CHF +18.1% |  | 2.2 | SNB removes the EUR/CHF floor, 15 Jan 2015 |
| Brexit vote, Jun 2016 | historical | 2016-06-23 to 2016-06-27 | no | GBP -11.3% |  | -9.58 | UK referendum result, 24-27 Jun 2016 |
| Dash for dollars, Mar 2020 | historical | 2020-03-06 to 2020-03-20 | no | MXN -17.5% |  | -22.15 | dash for dollars, March 2020 |
| USD surge, Aug-Sep 2022 | historical | 2022-08-01 to 2022-09-27 | no | GBP -13.3% |  | -18.65 | Fed hiking cycle, DXY peak 27 Sep 2022 |
| Taper tantrum, May-Aug 2013 | historical | 2013-05-22 to 2013-08-30 | no | INR -16.7% |  | -8.66 | EM selloff after Bernanke's taper remarks (BRL, INR) |
| USD +10% against all | hypothetical |  | no | EUR -10.0% |  | -28.91 | every exposure currency weakens 10% against USD, no propagation needed |
| EM selloff (BRL, MXN -15%, INR -10%) | hypothetical |  | yes | MXN -15.0% | AUD -10.1%, EUR -7.0%, GBP -6.9% | -24.57 | EM selloff; majors follow conditionally |
| EM selloff (BRL, MXN -15%, INR -10%) | hypothetical |  | no | MXN -15.0% |  | -11.46 | EM selloff; majors follow conditionally |
| EUR -10% | hypothetical |  | yes | EUR -10.0% | AUD -9.1%, CHF -8.8%, GBP -8.5% | -20.25 | euro-specific shock; others follow conditionally |
| EUR -10% | hypothetical |  | no | EUR -10.0% |  | -5.39 | euro-specific shock; others follow conditionally |
| JPY +10% | hypothetical |  | yes | JPY +10.0% | CHF +4.5%, AUD +3.6%, EUR +3.5% | 9.86 | yen +10% against USD; others follow conditionally, which mostly means broad USD weakness rather than an EM risk-off |
| JPY +10% | hypothetical |  | no | JPY +10.0% |  | 2.58 | yen +10% against USD; others follow conditionally, which mostly means broad USD weakness rather than an EM risk-off |

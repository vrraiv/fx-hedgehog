# Risk tables as of 2026-12-11

## Exposures by currency

| ccy | net (USD m) | net of hedges (USD m) |
|---|---|---|
| AUD | 9.92 | -1.83 |
| BRL | 22.59 | 5.99 |
| CAD | 21.14 | 4.07 |
| CHF | 10.91 | -5.44 |
| EUR | 32.22 | 9.33 |
| GBP | 26.03 | 5.57 |
| INR | 26.33 | 26.33 |
| JPY | 15.02 | -4.73 |
| MXN | 18.23 | 15.6 |
| SGD | 10.93 | -3.42 |

## VaR / ES, net exposure (USD m)

| method | ES 1d 95% | ES 1d 99% | ES 10d 95% | ES 10d 99% | ES 21d 95% | ES 21d 99% | VaR 1d 95% | VaR 1d 99% | VaR 10d 95% | VaR 10d 99% | VaR 21d 95% | VaR 21d 99% |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| historical simulation | 1.38 | 1.93 | 3.64 | 4.41 | 5.18 | 6.04 | 1.01 | 1.69 | 3.05 | 4 | 4.46 | 5.63 |
| Monte Carlo, t copula, EWMA 0.94 | 1.31 | 1.98 | 3.84 | 5.17 | 5.51 | 7.2 | 0.92 | 1.5 | 2.98 | 4.37 | 4.36 | 6.2 |
| Monte Carlo, t copula, EWMA 0.97 | 1.32 | 2 | 3.86 | 5.23 | 5.55 | 7.25 | 0.93 | 1.52 | 3.01 | 4.4 | 4.38 | 6.24 |
| normal, EWMA 0.94 | 1.24 | 1.6 | 3.92 | 5.06 | 5.68 | 7.34 | 0.99 | 1.4 | 3.13 | 4.42 | 4.53 | 6.41 |
| normal, EWMA 0.97 | 1.25 | 1.61 | 3.94 | 5.09 | 5.71 | 7.38 | 0.99 | 1.41 | 3.14 | 4.44 | 4.55 | 6.44 |
| normal, Ledoit-Wolf | 1.33 | 1.72 | 4.2 | 5.43 | 6.09 | 7.87 | 1.06 | 1.5 | 3.35 | 4.74 | 4.86 | 6.87 |
| normal, sample covariance | 1.34 | 1.73 | 4.23 | 5.46 | 6.12 | 7.91 | 1.07 | 1.51 | 3.37 | 4.77 | 4.88 | 6.91 |
| Student-t, EWMA 0.94 | 1.34 | 2.03 | 4.23 | 6.41 | 6.13 | 9.3 | 0.95 | 1.56 | 2.99 | 4.92 | 4.33 | 7.13 |
| Student-t, EWMA 0.97 | 1.35 | 2.04 | 4.26 | 6.45 | 6.17 | 9.35 | 0.95 | 1.56 | 3.01 | 4.95 | 4.36 | 7.17 |
| Student-t, Ledoit-Wolf | 1.44 | 2.17 | 4.54 | 6.88 | 6.58 | 9.97 | 1.01 | 1.67 | 3.21 | 5.27 | 4.65 | 7.64 |
| Student-t, sample covariance | 1.44 | 2.19 | 4.56 | 6.91 | 6.61 | 10.02 | 1.02 | 1.68 | 3.22 | 5.3 | 4.67 | 7.68 |

## VaR / ES, net of hedges exposure (USD m)

| method | ES 1d 95% | ES 1d 99% | ES 10d 95% | ES 10d 99% | ES 21d 95% | ES 21d 99% | VaR 1d 95% | VaR 1d 99% | VaR 10d 95% | VaR 10d 99% | VaR 21d 95% | VaR 21d 99% |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| historical simulation | 0.41 | 0.57 | 1.29 | 1.82 | 1.69 | 2.09 | 0.29 | 0.49 | 0.94 | 1.52 | 1.27 | 1.96 |
| Monte Carlo, t copula, EWMA 0.94 | 0.35 | 0.56 | 1.06 | 1.53 | 1.53 | 2.1 | 0.24 | 0.4 | 0.8 | 1.2 | 1.18 | 1.71 |
| Monte Carlo, t copula, EWMA 0.97 | 0.36 | 0.58 | 1.09 | 1.56 | 1.57 | 2.14 | 0.25 | 0.41 | 0.83 | 1.24 | 1.21 | 1.75 |
| normal, EWMA 0.94 | 0.34 | 0.43 | 1.06 | 1.37 | 1.54 | 1.99 | 0.27 | 0.38 | 0.85 | 1.2 | 1.23 | 1.74 |
| normal, EWMA 0.97 | 0.35 | 0.45 | 1.1 | 1.42 | 1.59 | 2.05 | 0.28 | 0.39 | 0.87 | 1.24 | 1.27 | 1.79 |
| normal, Ledoit-Wolf | 0.36 | 0.47 | 1.14 | 1.48 | 1.66 | 2.14 | 0.29 | 0.41 | 0.91 | 1.29 | 1.32 | 1.87 |
| normal, sample covariance | 0.36 | 0.47 | 1.14 | 1.48 | 1.66 | 2.14 | 0.29 | 0.41 | 0.91 | 1.29 | 1.32 | 1.87 |
| Student-t, EWMA 0.94 | 0.36 | 0.55 | 1.15 | 1.73 | 1.66 | 2.5 | 0.26 | 0.42 | 0.81 | 1.33 | 1.18 | 1.93 |
| Student-t, EWMA 0.97 | 0.37 | 0.56 | 1.18 | 1.78 | 1.71 | 2.58 | 0.27 | 0.43 | 0.84 | 1.37 | 1.22 | 1.99 |
| Student-t, Ledoit-Wolf | 0.39 | 0.59 | 1.23 | 1.86 | 1.79 | 2.69 | 0.28 | 0.45 | 0.87 | 1.43 | 1.27 | 2.07 |
| Student-t, sample covariance | 0.39 | 0.59 | 1.23 | 1.86 | 1.79 | 2.69 | 0.28 | 0.45 | 0.87 | 1.43 | 1.27 | 2.07 |

## Stress, net exposure

| scenario | kind | window | others propagated | largest move | largest implied moves | P&L (USD m) | note |
|---|---|---|---|---|---|---|---|
| CHF floor removed, Jan 2015 | historical | 2015-01-14 to 2015-01-16 | no | CHF +18.1% |  | 1.14 | SNB removes the EUR/CHF floor, 15 Jan 2015 |
| Brexit vote, Jun 2016 | historical | 2016-06-23 to 2016-06-27 | no | GBP -11.3% |  | -5.87 | UK referendum result, 24-27 Jun 2016 |
| Dash for dollars, Mar 2020 | historical | 2020-03-06 to 2020-03-20 | no | MXN -17.5% |  | -13.86 | dash for dollars, March 2020 |
| USD surge, Aug-Sep 2022 | historical | 2022-08-01 to 2022-09-27 | no | GBP -13.3% |  | -11.58 | Fed hiking cycle, DXY peak 27 Sep 2022 |
| Taper tantrum, May-Aug 2013 | historical | 2013-05-22 to 2013-08-30 | no | INR -16.7% |  | -7.03 | EM selloff after Bernanke's taper remarks (BRL, INR) |
| USD +10% against all | hypothetical |  | no | EUR -10.0% |  | -18.4 | every exposure currency weakens 10% against USD, no propagation needed |
| EM selloff (BRL, MXN -15%, INR -10%) | hypothetical |  | yes | MXN -15.0% | AUD -10.0%, EUR -7.1%, GBP -6.8% | -15.94 | EM selloff; majors follow conditionally |
| EM selloff (BRL, MXN -15%, INR -10%) | hypothetical |  | no | MXN -15.0% |  | -8.19 | EM selloff; majors follow conditionally |
| EUR -10% | hypothetical |  | yes | EUR -10.0% | AUD -9.1%, CHF -8.8%, GBP -8.4% | -12.36 | euro-specific shock; others follow conditionally |
| EUR -10% | hypothetical |  | no | EUR -10.0% |  | -3.07 | euro-specific shock; others follow conditionally |
| JPY +10% | hypothetical |  | yes | JPY +10.0% | CHF +4.6%, AUD +3.5%, EUR +3.5% | 5.91 | yen +10% against USD; others follow conditionally, which mostly means broad USD weakness rather than an EM risk-off |
| JPY +10% | hypothetical |  | no | JPY +10.0% |  | 1.58 | yen +10% against USD; others follow conditionally, which mostly means broad USD weakness rather than an EM risk-off |

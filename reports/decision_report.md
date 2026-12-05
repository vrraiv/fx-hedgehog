# FX hedging decision report as of 2026-11-23

## Summary

Generated 2026-12-01 00:19 UTC from market data retrieved 2026-12-01; data quality **WARN**; ES budget USD 4m at 21 days / 99%; exposure input: calendar_ar1 median forecast, averaged over the trading days of 2026-12.

## The question and the answer

*For a fixed Expected Shortfall budget at the 21-day horizon, what hedge ratios by currency minimise expected hedging cost, and how would that policy have performed out of sample from 2015 to the present, including March 2020 and 2022?*

**With a 21-day 99% Expected Shortfall budget of USD 4m, hedge EUR, GBP, CAD, JPY, AUD, CHF, SGD in full; MXN 62%, BRL 48%; leave INR unhedged.** That programme earns about USD 0.6m a year of carry against USD 0.4m of bid-ask spread, and cuts the ES of the forecast book from USD 14.4m to USD 4.0m. Out of sample from 2015 with a monthly rebalance (143 months), the policy's annualized P&L volatility is USD 4.6m against 10.0m unhedged and 2.4m for a full hedge; its total P&L is USD -10.9m (-30.6m unhedged, -24.5m full hedge), its maximum drawdown USD -18.4m (-36.3m unhedged). Its monthly loss exceeded its own ex-ante 99% VaR in 6 of 143 months, against about 1.4 expected if the risk model is right: too many (binomial p = 0.003). The monthly VaR covers the hedged forecast exposure only, so forecast error and intra-month exposure swings add risk it does not count. Its USD 13.5m lead over a full hedge is not statistically distinguishable from zero over 143 months (p = 0.37): it collected USD 39.9m more carry net of spread, which is known when the forwards are dealt, and lost USD 26.4m on the currency risk it left open, which is not.

| ccy | forecast exposure (USD m) | hedge ratio | forward notional (USD m) | carry % / yr (+ = costs) | spread bp | rate source |
|---|---|---|---|---|---|---|
| EUR | 48.5 | 1.00 | -48.5 | -1.39 | 0.5 | ecb:FM.D.U2.EUR.4F.KR.DFR.LEV |
| GBP | 39.1 | 1.00 | -39.1 | 0.07 | 0.7 | bis:D.GB |
| CAD | 25.3 | 1.00 | -25.3 | -1.43 | 0.7 | bis:D.CA |
| JPY | 19.6 | 1.00 | -19.6 | -2.66 | 0.6 | bis:D.JP |
| AUD | 13.2 | 1.00 | -13.2 | 0.92 | 0.9 | bis:D.AU |
| CHF | 23.0 | 1.00 | -23.0 | -3.93 | 0.8 | bis:D.CH |
| MXN | 26.2 | 0.62 | -16.2 | 2.40 | 3.0 | bis:D.MX |
| BRL | 28.2 | 0.47 | -13.4 | 9.71 | 8.0 | bis:D.BR |
| INR | 32.7 | 0.00 | 0.0 | 1.56 | 6.0 | bis:D.IN |
| SGD | 14.5 | 1.00 | -14.5 | 0.00 | 1.5 | proxy:USD:D.US |

Carry is the annualized forward discount of the currency against USD (positive: selling the currency forward costs money; negative: it earns). The optimizer spends the budget where risk reduction is expensive and hedges everything that is cheap or free to hedge: a full hedge costs USD 2.34m a year for zero residual ES, while at the USD 4m budget the cost is USD -0.26m a year (negative = the programme earns carry). Beyond a budget of about USD 10m the constraint stops binding and the policy is simply 'hedge every currency whose forward earns carry', which is the cheapest book regardless of risk. The out-of-sample evidence is in the policy section below.

## Data and quality

Market data: 8 checks on 2026-12-01 retrievals, overall **WARN** (`reports/quality_report.md`, `reports/alerts.md`). Sources are FRED H.10 noon rates (primary), Bank of Canada and ECB crosses (reconciliation and fallback), BIS policy rates and effective exchange rates, the ECB deposit rate, and US and Canadian retail sales for the seasonality of the synthetic flows. The flows themselves are generated from `config/flows.yaml`; no real company's data is used.

| check | status | summary |
|---|---|---|
| cache_complete | PASS | all 66 registered series cached |
| schema | PASS | all cached files well-formed |
| staleness | WARN | 1 series stale or lagging |
| reconciliation | PASS | all 20 currency/source pairs within tolerance |
| master_completeness | PASS | 0 NULL cells across 10 currencies; 1 cells filled from BoC/ECB |
| calendar | PASS | no gaps longer than 6 calendar days |
| return_outliers | WARN | 33 daily moves beyond 6 EWMA sigma: 30 confirmed by every other source, 3 by some, 0 by none (review, not necessarily errors) |
| rates_range | PASS | all 11 rate series within [-2.0, 40.0] percent |

## Exposure waterfall

Net open exposure by currency on 2026-11-23, USD millions. *Gross* is the sum of the absolute components (receivables in flight, cash balances, merchant payables, intercompany loans) across the four entities; *net* nets them within a currency across entities; *net of hedges* adds the forwards in force on that date (the optimizer's positions where the policy has dealt, else the legacy 50% placeholder). Netting takes the group from USD 2,081m gross to 304m of absolute net exposure, and hedges to 232m. The largest net position is EUR at USD 56.7m. A negative net-of-hedges figure on a month-end is expected: exposure in the synthetic business dips on the last day of the month when fees are swept and weekly payouts land, while the forward in force was sized on the average forecast over the whole month and runs until the next rebalance (ADR-0013; the history figure plots monthly averages for that reason).

| ccy | gross | net | hedges | net of hedges |
|---|---|---|---|---|
| EUR | 768.5 | 56.7 | -11.5 | 45.2 |
| GBP | 568.4 | 43.5 | -9.7 | 33.8 |
| INR | 48.4 | 33.6 | 0.0 | 33.6 |
| CAD | 387.6 | 33.4 | -9.7 | 23.7 |
| BRL | 43.1 | 29.9 | -8.1 | 21.8 |
| MXN | 61.8 | 29.4 | 0.0 | 29.4 |
| JPY | 42.2 | 24.5 | -11.1 | 13.5 |
| CHF | 67.1 | 20.1 | -7.1 | 13.0 |
| SGD | 44.5 | 17.3 | -7.9 | 9.4 |
| AUD | 49.4 | 15.4 | -6.8 | 8.6 |
| total (absolute values) | 2,081.0 | 303.8 | 71.8 | 232.0 |

![exposure waterfall](figures/exposure_waterfall.png)

![exposure history](figures/exposure_history.png)

By entity on the same date (USD m; the US parent's intercompany loans are the subsidiaries' intercompany liabilities):

| entity | ccy | receivables in flight | cash balance | merchant payable | intercompany | net |
|---|---|---|---|---|---|---|
| CA | CAD | 81.2 | 35.7 | -102.7 | -53.2 | -39.0 |
| CA | USD | 44.4 | 18.4 | -33.2 | 0.0 | 29.6 |
| EA | CHF | 20.3 | 12.5 | -17.7 | 0.0 | 15.1 |
| EA | EUR | 179.7 | 116.3 | -264.4 | -62.4 | -30.7 |
| EA | GBP | 28.6 | 18.5 | -25.3 | 0.0 | 21.7 |
| UK | CHF | 6.3 | 4.5 | -5.8 | 0.0 | 5.0 |
| UK | EUR | 32.8 | 21.3 | -29.2 | 0.0 | 25.0 |
| UK | GBP | 127.1 | 82.1 | -187.4 | -49.7 | -27.9 |
| US | AUD | 23.0 | 9.4 | -17.0 | 0.0 | 15.4 |
| US | BRL | 27.3 | 9.2 | -6.6 | 0.0 | 29.9 |
| US | CAD | 28.4 | 12.1 | -21.2 | 53.2 | 72.4 |
| US | EUR | 0.0 | 0.0 | 0.0 | 62.4 | 62.4 |
| US | GBP | 0.0 | 0.0 | 0.0 | 49.7 | 49.7 |
| US | INR | 29.9 | 11.2 | -7.4 | 0.0 | 33.6 |
| US | JPY | 23.9 | 9.5 | -8.8 | 0.0 | 24.5 |
| US | MXN | 33.2 | 12.4 | -16.2 | 0.0 | 29.4 |
| US | SGD | 21.5 | 9.4 | -13.6 | 0.0 | 17.3 |
| US | USD | 405.8 | 170.9 | -504.1 | 0.0 | 72.6 |

## Exposure forecast and its calibration

The hedge is sized on the forecast of net exposure averaged over the month the forward covers, not on today's book, because today's receivables will have settled by then. The model is a calendar-structural regression of log exposure on weekday, month-end and month-start position, month and trend, with AR(1) errors (ADR-0011). Rolling-origin evaluation over monthly origins from 2014 against a seasonal-naive baseline (the value on the same weekday four weeks earlier):

| horizon (days) | pinball loss, % of exposure | median abs. error, % | 50% interval coverage | 80% interval coverage | 95% interval coverage | skill vs naive |
|---|---|---|---|---|---|---|
| 1 | 2.8 | 9.9 | 0.42 | 0.71 | 0.87 | 0.26 |
| 5 | 1.6 | 5.6 | 0.39 | 0.68 | 0.86 | 0.50 |
| 10 | 1.6 | 5.6 | 0.37 | 0.66 | 0.84 | 0.46 |
| 21 | 2.2 | 7.6 | 0.41 | 0.68 | 0.85 | 0.64 |
| 42 | 2.4 | 8.5 | 0.40 | 0.70 | 0.86 | 0.59 |
| 63 | 2.2 | 7.7 | 0.40 | 0.70 | 0.84 | 0.62 |

At the policy horizon the model's skill against the naive is 0.64 (pinball loss reduced by 64%) and its nominal 95% interval covers 85% of outcomes. The intervals are therefore too narrow; the report states that rather than widening them after the fact, and the hedge policy uses the median, not the band. The skill is also an upper bound: the regression has the same terms (weekday, month end, month, trend, AR(1)) the synthetic flows were generated with, so it is correctly specified by construction; on a real book it would have to find that structure. The calibration figure shows coverage by horizon and quantile.

![forecast calibration](figures/forecast_calibration.png)

Latest 21-day-ahead forecast (currency units):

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

## Risk model: VaR, Expected Shortfall and the coverage verdicts

Expected Shortfall at 21 days / 99% on 2026-11-23, USD m, for every method family in the engine, on the net exposure and on the exposure net of hedges in force:

| model | net | net of hedges |
|---|---|---|
| historical simulation | 9.4 | 6.9 |
| Monte Carlo, t copula, EWMA 0.94 | 12.2 | 9.3 |
| Monte Carlo, t copula, EWMA 0.97 | 11.7 | 8.9 |
| normal, EWMA 0.94 | 12.5 | 9.4 |
| normal, EWMA 0.97 | 11.9 | 9.0 |
| normal, Ledoit-Wolf | 12.7 | 9.5 |
| normal, sample covariance | 12.8 | 9.6 |
| Student-t, EWMA 0.94 | 16.0 | 12.1 |
| Student-t, EWMA 0.97 | 15.3 | 11.6 |
| Student-t, Ledoit-Wolf | 16.3 | 12.2 |
| Student-t, sample covariance | 16.4 | 12.3 |

Which of these to believe is decided by the one-day coverage backtest on the net exposure from 2015 (Kupiec unconditional coverage, Christoffersen independence, Basel traffic light, Acerbi-Szekely Z2 for ES). A verdict of PASS needs every p-value at or above 0.05. Passing: none.

| model | confidence | exceptions | expected | back-to-back | Kupiec p | Christoffersen p | traffic light | Acerbi-Szekely Z2 p | verdict |
|---|---|---|---|---|---|---|---|---|---|
| historical simulation | 95% | 136 | 148.6 | 18 | 0.28 | 0.00 | n/a | 0.84 | FAIL |
| historical simulation | 99% | 29 | 29.7 | 5 | 0.89 | 0.00 | green | 0.56 | FAIL |
| normal, sample covariance | 95% | 127 | 148.6 | 17 | 0.06 | 0.00 | n/a | 0.64 | FAIL |
| normal, sample covariance | 99% | 41 | 29.7 | 8 | 0.05 | 0.00 | green | 0.00 | FAIL |
| normal, EWMA 0.94 | 95% | 155 | 148.6 | 16 | 0.59 | 0.01 | n/a | 0.01 | FAIL |
| normal, EWMA 0.94 | 99% | 50 | 29.7 | 4 | 0.00 | 0.01 | green | 0.00 | FAIL |
| Student-t, EWMA 0.94 | 95% | 170 | 148.6 | 18 | 0.08 | 0.01 | n/a | 0.03 | FAIL |
| Student-t, EWMA 0.94 | 99% | 32 | 29.7 | 3 | 0.68 | 0.00 | green | 0.19 | FAIL |
| Student-t, EWMA 0.97 | 95% | 166 | 148.6 | 19 | 0.15 | 0.00 | n/a | 0.09 | FAIL |
| Student-t, EWMA 0.97 | 99% | 37 | 29.7 | 3 | 0.20 | 0.01 | green | 0.10 | FAIL |
| Student-t, GARCH(1,1) volatilities | 95% | 160 | 148.6 | 18 | 0.34 | 0.00 | n/a | 0.22 | FAIL |
| Student-t, GARCH(1,1) volatilities | 99% | 29 | 29.7 | 2 | 0.89 | 0.03 | green | 0.44 | FAIL |

The model was chosen before that window opens: over 752 days of 2012-2014, scoring VaR and ES together with the FZ0 loss, the Student-t, EWMA 0.94 model scored best of the models the optimizer can use. The runner-up, the Student-t, GARCH(1,1) volatilities model, is not distinguishable from it (Diebold-Mariano p = 0.77), and scores slightly better after 2015; the choice is kept, not revisited. No model passes every test at 99% on this book. The optimizer uses the Student-t, EWMA 0.94 model, which fails on independence (Christoffersen): 32 exceptions against 29.7 expected (Kupiec p = 0.68), Christoffersen p = 0.00, Acerbi-Szekely p = 0.19. The independence failure rests on 3 exceptions that came the day after another: the model is right on average but slow to react inside a shock, so in a stressed week its ES budget is a looser bound than it looks. Its tail index is 5.2 on the latest window. Multi-day coverage is not tested formally because overlapping windows break the tests' independence assumption (ADR-0010); the 21-day ES is the one-day model scaled by the square-root of time under the t distribution.

## Stress

Historical replays of five episodes and four hypothetical shocks applied to the net exposure on 2026-11-23, P&L in USD m. *Propagated* means the shock is given to the named currencies and the others move by their Gaussian conditional expectation under the 1,000-day covariance, listed as the largest implied moves; otherwise only the named currencies move. Shocks are quoted against USD, so a conditional move partly expresses broad USD strength or weakness.

| scenario | kind | largest move | others propagated | largest implied moves | net | net of hedges |
|---|---|---|---|---|---|---|
| CHF floor removed, Jan 2015 | historical | CHF +18.1% | no |  | 2.2 | 1.2 |
| Brexit vote, Jun 2016 | historical | GBP -11.3% | no |  | -9.6 | -7.8 |
| Dash for dollars, Mar 2020 | historical | MXN -17.5% | no |  | -22.2 | -17.2 |
| USD surge, Aug-Sep 2022 | historical | GBP -13.3% | no |  | -18.6 | -13.6 |
| Taper tantrum, May-Aug 2013 | historical | INR -16.7% | no |  | -8.7 | -8.2 |
| USD +10% against all | hypothetical | EUR -10.0% | no |  | -28.9 | -22.1 |
| EM selloff (BRL, MXN -15%, INR -10%) | hypothetical | MXN -15.0% | no |  | -11.5 | -10.3 |
| EM selloff (BRL, MXN -15%, INR -10%) | hypothetical | MXN -15.0% | yes | AUD -10.1%, EUR -7.0%, GBP -6.9% | -24.6 | -19.5 |
| EUR -10% | hypothetical | EUR -10.0% | no |  | -5.4 | -4.3 |
| EUR -10% | hypothetical | EUR -10.0% | yes | AUD -9.1%, CHF -8.8%, GBP -8.5% | -20.3 | -15.0 |
| JPY +10% | hypothetical | JPY +10.0% | no |  | 2.6 | 1.4 |
| JPY +10% | hypothetical | JPY +10.0% | yes | CHF +4.5%, AUD +3.6%, EUR +3.5% | 9.9 | 6.8 |

## Cost of risk reduction: the frontier and the chosen point

The frontier traces the minimum expected hedging cost (carry plus spread, per year) for every ES budget from zero (full hedge) to the unhedged ES. A full hedge costs USD 2.34m a year for zero residual ES, while at the USD 4m budget the cost is USD -0.26m a year (negative = the programme earns carry). Beyond a budget of about USD 10m the constraint stops binding and the policy is simply 'hedge every currency whose forward earns carry', which is the cheapest book regardless of risk. Reference policies at today's exposures:

| policy | residual ES (USD m) | expected cost (USD m / yr, + = cost) |
|---|---|---|
| unhedged | 14.38 | 0.00 |
| legacy 50% | 7.90 | 1.06 |
| full hedge | 0.00 | 2.34 |
| optimizer | 4.00 | -0.27 |

![cost-risk frontier](figures/hedge_frontier.png)

The optimizer is a convex programme (linear cost, ES of a linear book under an elliptical distribution is a norm of an affine function of the ratios) solved with SLSQP. A 10 bp penalty on the change in notional since the previous month is added to the objective as a preference for a stable programme; it reduces month-to-month swings in the ratios without measurably changing P&L, volatility or cost (ADR-0012).

## Out-of-sample policy performance, 2015 to the present

Walk-forward backtest, monthly rebalance from 2015-01-01, one-month forwards priced by covered interest parity at each origin, hedging the median forecast averaged over the month each forward covers; P&L marked on the actual daily exposure path with forward mark-to-market, carry accrual and spread (ADR-0013). No look-ahead: covariance, tail index, rates and forecasts use data up to the origin only.

| policy | P&L vol / yr | total P&L | hedging cost / yr (+ = cost) | max drawdown | worst month | months loss > ex-ante VaR | months losing > USD 4m | share of months budget binds |
|---|---|---|---|---|---|---|---|---|
| unhedged | 10.0 | -30.6 | 0.0 | -36.3 | -7.2 | 4 | 13 | 0.00 |
| legacy 50% | 5.3 | -26.6 | 1.3 | -27.3 | -3.8 | 5 | 0 | 0.00 |
| full hedge | 2.4 | -24.5 | 2.5 | -25.2 | -3.7 | 81 | 0 | 0.00 |
| optimizer | 4.6 | -10.9 | -0.9 | -18.4 | -5.0 | 6 | 2 | 0.58 |

USD m. Hedging cost is carry plus bid-ask spread per year, positive when the hedges cost money, the same convention as the frontier above. Months losing more than the budget is a plain loss frequency, comparable across policies; the model test is the count of months beyond each policy's own ex-ante 99% VaR, about 1% of months if the model is right. A full hedge of the forecast has no ex-ante risk in the model, so every month it loses counts: its risk is all forecast error.

Mean optimizer hedge ratio over the backtest: EUR 1.00, GBP 1.00, CAD 1.00, JPY 0.94, AUD 0.96, CHF 0.99, MXN 0.19, BRL 0.08, INR 0.00, SGD 0.98.

![cumulative P&L by policy](figures/policy_cumulative_pnl.png)

![optimizer hedge ratios by month](figures/policy_hedge_ratios.png)

**March 2020 and 2022.** Monthly P&L by policy in the four stress months, USD m:

| month | unhedged | legacy 50% | full hedge | optimizer | optimizer ex-ante ES |
|---|---|---|---|---|---|
| 2020-03 | -6.7 | -3.7 | 0.4 | -5.0 | 3.7 |
| 2020-04 | 0.2 | 0.2 | 0.1 | -0.1 | 4.0 |
| 2022-09 | -5.1 | -2.3 | 0.6 | -0.3 | 4.0 |
| 2022-10 | 0.5 | -0.1 | -0.8 | -0.4 | 4.0 |

The optimizer's worst of the four was 2020-03 at USD -5.0m against an ex-ante ES of 3.7m: the budget bounds the risk of the hedged *forecast* exposure, not forecast error or intra-month exposure swings, which is also why the full hedge keeps USD 2.4m of annual P&L volatility.

**By year** (total P&L, USD m):

| year | unhedged | legacy 50% | full hedge | optimizer | optimizer months losing > USD 4m |
|---|---|---|---|---|---|
| 2015 | -14.2 | -8.7 | -3.2 | -7.8 | 0 |
| 2016 | -2.7 | -3.6 | -4.8 | 0.8 | 0 |
| 2017 | 9.1 | 3.2 | -2.4 | 2.7 | 0 |
| 2018 | -8.9 | -5.5 | -1.5 | -3.6 | 0 |
| 2019 | 1.8 | 0.6 | -0.3 | 1.8 | 0 |
| 2020 | 4.1 | 2.2 | 0.6 | -3.2 | 1 |
| 2021 | -7.7 | -5.0 | -1.8 | -1.0 | 0 |
| 2022 | -5.2 | -2.0 | 0.6 | 3.6 | 0 |
| 2023 | 8.6 | 3.5 | -1.9 | 5.6 | 0 |
| 2024 | -18.5 | -9.6 | -0.6 | -7.7 | 0 |
| 2025 | 14.4 | 5.8 | -3.1 | 4.8 | 0 |
| 2026 | -11.4 | -7.6 | -6.1 | -6.8 | 1 |

![monthly P&L distribution by policy](figures/policy_monthly_pnl.png)

## What this model does not know

* **The business is synthetic.** Volumes, settlement lags, payout cadences and the 2020 regimes are stylized and calibrated only to public retail-sales seasonality (ADR-0008). The *method* transfers to a real book; the numbers do not.
* **The ES budget covers the hedged forecast exposure only.** Forecast error and intra-month exposure variation are outside it: the model sees no risk in a full hedge of the forecast, yet that policy keeps USD 2.4m of annual P&L volatility (ADR-0013). Its monthly loss exceeded its own ex-ante 99% VaR in 6 of 143 months, against about 1.4 expected if the risk model is right: too many (binomial p = 0.003). The monthly VaR covers the hedged forecast exposure only, so forecast error and intra-month exposure swings add risk it does not count. A budget meant to bound realized monthly loss would need to be set lower, or the policy would need an intra-month adjustment rule (backlog B17).
* **Forecast intervals are too narrow.** The nominal 95% band covers 85% at the 21-day horizon (ADR-0011, backlog B16). The policy uses the median, so this affects the risk statement, not the hedge sizes. Its skill is flattered too: the model has the generator's own terms, a correct specification a real book would not hand it.
* **Carry is an expected cost under a random-walk spot.** Realized hedging cost in the backtest includes the spot move and can have either sign; the carry signal itself is not a forecast of returns (hedging primer, section 3).
* **Economic exposure, not accounting exposure.** The hedge is sized on the consolidated net position per currency. Transaction exposure (an entity's balances in a foreign currency, remeasured through earnings) and translation exposure (a subsidiary's position in its own currency, which moves equity on consolidation) are netted, so the programme protects the USD value of the group, not reported earnings (methodology 4.5, backlog B21).
* **Forwards only.** No options, no cross-currency basis, no NDF basis for BRL and INR; one-way spreads are stylized round numbers from `config/hedge.yaml` (hedging primer, section 5; backlog B3, B4, B18).
* **Forwards are priced off central-bank policy rates**, the ECB deposit rate for the euro area, so carry ignores rate changes expected within the month; one- and three-month OIS rates would be better but are not freely available. The SGD rate is a flagged USD proxy, so SGD carry is zero by construction (ADR-0015, backlog B1, B2).
* **Coverage is tested at one day.** The 21-day ES is a scaled one-day model; the overlapping-window tests at longer horizons have too little power to be decisive (ADR-0010, backlog B11).
* **One risk model inside the optimizer, and it does not pass every test.** The Student-t EWMA model was chosen on the coverage backtest over the same 2015-2026 period the policy is evaluated on, and on the current book its exceptions cluster. The engine reports every model so the choice can be revisited.
* **Fixing-time mismatches** between sources (noon New York, 14:15 CET, Bank of Canada daily average) are reconciled within tolerance, not modelled (ADR-0005).
* **Weekday calendar, no holidays**, for settlement and payouts (backlog B9).

## Reproducing this report

```bash
uv sync --all-groups
uv run fxrisk all      # fetch (cache) -> quality -> flows -> exposure -> forecast -> backtest -> hedge -> risk -> report
```

Every number above is read from the DuckDB tables the stages write (`data/fxrisk.duckdb`); `fxrisk report` recomputes nothing. Inputs: `config/flows.yaml` (the stylized business), `config/hedge.yaml` (budget, costs, policies), `data/cache/` (market data with provenance in `manifest.json`). Methods: `docs/methodology.md`; decisions: `docs/decisions/`; instrument mechanics: `docs/hedging-primer.md`. Package version 0.1.0.

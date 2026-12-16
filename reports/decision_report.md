# FX hedging decision report as of 2026-12-11

## Summary

Generated 2026-12-16 20:26 UTC from market data retrieved 2026-12-16; data quality **WARN**; ES budget USD 4m at 21 days / 99%; exposure input: calendar_ar1 median forecast, averaged over the trading days of 2027-01.

## The question and the answer

*For a fixed Expected Shortfall budget at the 21-day horizon, what hedge ratios by currency minimise expected hedging cost, and how would that policy have performed out of sample from 2015 to the present, including March 2020 and 2022?*

**With a 21-day 99% Expected Shortfall budget of USD 4m, hedge EUR, GBP, CAD, JPY, AUD, CHF, SGD in full; MXN 11%, BRL 41%; leave INR unhedged.** That programme earns about USD 1.3m a year of carry against USD 0.2m of bid-ask spread, and cuts the ES of the forecast book from USD 10.9m to USD 4.0m. Out of sample from 2015 with a monthly rebalance (144 months), the policy's annualized P&L volatility is USD 4.6m against 10.0m unhedged and 2.4m for a full hedge; its total P&L is USD -9.8m (-31.7m unhedged, -23.6m full hedge), its maximum drawdown USD -18.4m (-36.3m unhedged). Its monthly loss exceeded its own ex-ante 99% VaR in 5 of 144 months, against about 1.4 expected if the risk model is right: too many (binomial p = 0.015). The monthly VaR covers the hedged forecast exposure only, so forecast error and intra-month exposure swings add risk it does not count. Its USD 13.8m lead over a full hedge is not statistically distinguishable from zero over 144 months (p = 0.36): it collected USD 40.0m more carry net of spread, which is known when the forwards are dealt, and lost USD 26.2m on the currency risk it left open, which is not.

| ccy | forecast exposure (USD m) | hedge ratio | forward notional (USD m) | carry % / yr (+ = costs) | spread bp | rate source |
|---|---|---|---|---|---|---|
| EUR | 42.0 | 1.00 | -42.0 | -1.64 | 0.5 | ecb:FM.D.U2.EUR.4F.KR.DFR.LEV |
| GBP | 33.5 | 1.00 | -33.5 | -0.18 | 0.7 | bis:D.GB |
| CAD | 22.3 | 1.00 | -22.3 | -1.68 | 0.7 | bis:D.CA |
| JPY | 15.9 | 1.00 | -15.9 | -2.91 | 0.6 | bis:D.JP |
| AUD | 10.6 | 1.00 | -10.6 | 0.67 | 0.9 | bis:D.AU |
| CHF | 18.2 | 1.00 | -18.2 | -4.18 | 0.8 | bis:D.CH |
| MXN | 20.2 | 0.11 | -2.3 | 2.14 | 3.0 | bis:D.MX |
| BRL | 24.1 | 0.41 | -9.8 | 9.46 | 8.0 | bis:D.BR |
| INR | 27.3 | 0.00 | 0.0 | 1.81 | 6.0 | manual:INR |
| SGD | 12.0 | 1.00 | -12.0 | 0.00 | 1.5 | proxy:USD:D.US |

Carry is the annualized forward discount of the currency against USD (positive: selling the currency forward costs money; negative: it earns). The optimizer spends the budget where risk reduction is expensive and hedges everything that is cheap or free to hedge: a full hedge costs USD 1.58m a year for zero residual ES, while the recommended programme at the USD 4m budget costs USD -1.06m a year (negative = the programme earns carry; the frontier curve is traced without turnover penalties). Beyond a budget of about USD 7.12m the constraint stops binding and the policy is simply 'hedge every currency whose forward earns carry', which is the cheapest book regardless of risk. The out-of-sample evidence is in the policy section below.

## Data and quality

Market data: 9 checks on 2026-12-16 retrievals, overall **WARN** (`reports/quality_report.md`, `reports/alerts.md`). Sources are FRED H.10 noon rates (primary), Bank of Canada and ECB crosses (reconciliation and fallback), BIS policy rates and effective exchange rates, the ECB deposit rate, and US and Canadian retail sales for the seasonality of the synthetic flows. The flows themselves are generated from `config/flows.yaml`; no real company's data is used.

| check | status | summary |
|---|---|---|
| cache_complete | PASS | all 66 registered series cached |
| schema | PASS | all cached files well-formed |
| staleness | WARN | 3 series stale or lagging |
| reconciliation | PASS | all 20 currency/source pairs within tolerance |
| master_completeness | PASS | 0 NULL cells across 10 currencies; 1 cells filled from BoC/ECB |
| calendar | PASS | no gaps longer than 6 calendar days |
| return_outliers | WARN | 33 daily moves beyond 6 EWMA sigma: 30 confirmed by every other source, 3 by some, 0 by none (review, not necessarily errors) |
| rates_range | PASS | all 11 rate series within [-2.0, 40.0] percent |
| manual_rates | WARN | 1 manual policy-rate entries, 1 in use |

## Exposure waterfall

Net open exposure by currency on 2026-12-11, USD millions. *Gross* is the sum of the absolute components (receivables in flight, cash balances, merchant payables, intercompany loans) across the four entities; *net* nets them within a currency across entities; *net of hedges* adds the forwards in force on that date (the optimizer's positions where the policy has dealt, else the legacy 50% placeholder). Netting takes the group from USD 1,338m gross to 193m of absolute net exposure, and hedges to 82m. The largest net position is EUR at USD 32.2m. A negative net-of-hedges figure on a month-end is expected: exposure in the synthetic business dips on the last day of the month when fees are swept and weekly payouts land, while the forward in force was sized on the average forecast over the whole month and runs until the next rebalance (ADR-0013; the history figure plots monthly averages for that reason).

| ccy | gross | net | hedges | net of hedges |
|---|---|---|---|---|
| EUR | 466.6 | 32.2 | -22.9 | 9.3 |
| INR | 38.2 | 26.3 | 0.0 | 26.3 |
| GBP | 367.6 | 26.0 | -20.5 | 5.6 |
| BRL | 32.7 | 22.6 | -16.6 | 6.0 |
| CAD | 272.6 | 21.1 | -17.1 | 4.1 |
| MXN | 38.5 | 18.2 | -2.6 | 15.6 |
| JPY | 25.9 | 15.0 | -19.8 | -4.7 |
| SGD | 28.0 | 10.9 | -14.4 | -3.4 |
| CHF | 35.3 | 10.9 | -16.4 | -5.4 |
| AUD | 32.3 | 9.9 | -11.8 | -1.8 |
| total (absolute values) | 1,337.7 | 193.3 | 141.9 | 82.3 |

![exposure waterfall](figures/exposure_waterfall.png)

![exposure history](figures/exposure_history.png)

By entity on the same date (USD m; the US parent's intercompany loans are the subsidiaries' intercompany liabilities):

| entity | ccy | receivables in flight | cash balance | merchant payable | intercompany | net |
|---|---|---|---|---|---|---|
| CA | CAD | 37.3 | 29.3 | -58.2 | -53.2 | -44.8 |
| CA | USD | 20.0 | 15.0 | -18.2 | 0.0 | 16.7 |
| EA | CHF | 9.7 | 7.6 | -9.2 | 0.0 | 8.2 |
| EA | EUR | 91.5 | 68.6 | -140.8 | -61.8 | -42.5 |
| EA | GBP | 14.8 | 11.4 | -13.9 | 0.0 | 12.3 |
| UK | CHF | 3.4 | 2.4 | -3.0 | 0.0 | 2.7 |
| UK | EUR | 15.8 | 11.7 | -14.6 | 0.0 | 12.9 |
| UK | GBP | 71.7 | 49.6 | -107.6 | -49.3 | -35.6 |
| US | AUD | 12.2 | 8.9 | -11.2 | 0.0 | 9.9 |
| US | BRL | 20.0 | 7.7 | -5.1 | 0.0 | 22.6 |
| US | CAD | 15.4 | 11.6 | -14.3 | 53.2 | 65.9 |
| US | EUR | 0.0 | 0.0 | 0.0 | 61.8 | 61.8 |
| US | GBP | 0.0 | 0.0 | 0.0 | 49.3 | 49.3 |
| US | INR | 23.5 | 8.8 | -5.9 | 0.0 | 26.3 |
| US | JPY | 12.0 | 8.5 | -5.4 | 0.0 | 15.0 |
| US | MXN | 17.9 | 10.5 | -10.1 | 0.0 | 18.2 |
| US | SGD | 11.3 | 8.1 | -8.6 | 0.0 | 10.9 |
| US | USD | 231.5 | 168.0 | -353.3 | 0.0 | 46.2 |

## Exposure forecast and its calibration

The hedge is sized on the forecast of net exposure averaged over the month the forward covers, not on today's book, because today's receivables will have settled by then. The model is a calendar-structural regression of log exposure on weekday, month-end and month-start position, month and trend, with AR(1) errors (ADR-0011). Rolling-origin evaluation over monthly origins from 2014 against a seasonal-naive baseline (the value on the same weekday four weeks earlier):

| horizon (days) | pinball loss, % of exposure | median abs. error, % | 50% interval coverage | 80% interval coverage | 95% interval coverage | skill vs naive |
|---|---|---|---|---|---|---|
| 1 | 2.7 | 9.8 | 0.43 | 0.71 | 0.87 | 0.26 |
| 5 | 1.6 | 5.6 | 0.39 | 0.68 | 0.86 | 0.50 |
| 10 | 1.6 | 5.6 | 0.37 | 0.66 | 0.84 | 0.47 |
| 21 | 2.2 | 7.6 | 0.41 | 0.68 | 0.85 | 0.64 |
| 42 | 2.4 | 8.5 | 0.40 | 0.70 | 0.86 | 0.59 |
| 63 | 2.2 | 7.7 | 0.40 | 0.69 | 0.84 | 0.62 |

At the policy horizon the model's skill against the naive is 0.64 (pinball loss reduced by 64%) and its nominal 95% interval covers 85% of outcomes. The intervals are therefore too narrow; the report states that rather than widening them after the fact, and the hedge policy uses the median, not the band. The skill is also an upper bound: the regression has the same terms (weekday, month end, month, trend, AR(1)) the synthetic flows were generated with, so it is correctly specified by construction; on a real book it would have to find that structure. The calibration figure shows coverage by horizon and quantile.

![forecast calibration](figures/forecast_calibration.png)

Latest 21-day-ahead forecast (currency units):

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

## Risk model: VaR, Expected Shortfall and the coverage verdicts

Expected Shortfall at 21 days / 99% on 2026-12-11, USD m, for every method family in the engine, on the net exposure and on the exposure net of hedges in force:

| model | net | net of hedges |
|---|---|---|
| historical simulation | 6.0 | 2.1 |
| Monte Carlo, t copula, EWMA 0.94 | 7.2 | 2.1 |
| Monte Carlo, t copula, EWMA 0.97 | 7.3 | 2.1 |
| normal, EWMA 0.94 | 7.3 | 2.0 |
| normal, EWMA 0.97 | 7.4 | 2.1 |
| normal, Ledoit-Wolf | 7.9 | 2.1 |
| normal, sample covariance | 7.9 | 2.1 |
| Student-t, EWMA 0.94 | 9.3 | 2.5 |
| Student-t, EWMA 0.97 | 9.3 | 2.6 |
| Student-t, Ledoit-Wolf | 10.0 | 2.7 |
| Student-t, sample covariance | 10.0 | 2.7 |

Which of these to believe is decided by the one-day coverage backtest on the net exposure from 2015 (Kupiec unconditional coverage, Christoffersen independence, Basel traffic light, Acerbi-Szekely Z2 for ES). A verdict of PASS needs every p-value at or above 0.05. Passing: none.

| model | confidence | exceptions | expected | back-to-back | Kupiec p | Christoffersen p | traffic light | Acerbi-Szekely Z2 p | verdict |
|---|---|---|---|---|---|---|---|---|---|
| historical simulation | 95% | 137 | 149.3 | 18 | 0.30 | 0.00 | n/a | 0.84 | FAIL |
| historical simulation | 99% | 29 | 29.9 | 5 | 0.88 | 0.00 | green | 0.57 | FAIL |
| normal, sample covariance | 95% | 128 | 149.3 | 17 | 0.07 | 0.00 | n/a | 0.63 | FAIL |
| normal, sample covariance | 99% | 41 | 29.9 | 8 | 0.05 | 0.00 | green | 0.00 | FAIL |
| normal, EWMA 0.94 | 95% | 156 | 149.3 | 16 | 0.57 | 0.01 | n/a | 0.01 | FAIL |
| normal, EWMA 0.94 | 99% | 50 | 29.9 | 4 | 0.00 | 0.01 | green | 0.00 | FAIL |
| Student-t, EWMA 0.94 | 95% | 171 | 149.3 | 18 | 0.07 | 0.01 | n/a | 0.03 | FAIL |
| Student-t, EWMA 0.94 | 99% | 32 | 29.9 | 3 | 0.70 | 0.00 | green | 0.20 | FAIL |
| Student-t, EWMA 0.97 | 95% | 167 | 149.3 | 19 | 0.14 | 0.00 | n/a | 0.10 | FAIL |
| Student-t, EWMA 0.97 | 99% | 37 | 29.9 | 3 | 0.20 | 0.01 | green | 0.10 | FAIL |
| Student-t, GARCH(1,1) volatilities | 95% | 161 | 149.3 | 18 | 0.33 | 0.00 | n/a | 0.20 | FAIL |
| Student-t, GARCH(1,1) volatilities | 99% | 29 | 29.9 | 2 | 0.88 | 0.03 | green | 0.43 | FAIL |

The model was chosen before that window opens: over 752 days of 2012-2014, scoring VaR and ES together with the FZ0 loss, the Student-t, EWMA 0.94 model scored best of the models the optimizer can use. The runner-up, the Student-t, GARCH(1,1) volatilities model, is not distinguishable from it (Diebold-Mariano p = 0.77), and scores slightly better after 2015; the choice is kept, not revisited. No model passes every test at 99% on this book. The optimizer uses the Student-t, EWMA 0.94 model, which fails on independence (Christoffersen): 32 exceptions against 29.9 expected (Kupiec p = 0.70), Christoffersen p = 0.00, Acerbi-Szekely p = 0.20. The independence failure rests on 3 exceptions that came the day after another: the model is right on average but slow to react inside a shock, so in a stressed week its ES budget is a looser bound than it looks. Its tail index is 5.5 on the latest window. Multi-day coverage is not tested formally because overlapping windows break the tests' independence assumption (ADR-0010); the 21-day ES is the one-day model scaled by the square-root of time under the t distribution.

## Stress

Historical replays of five episodes and four hypothetical shocks applied to the net exposure on 2026-12-11, P&L in USD m. *Propagated* means the shock is given to the named currencies and the others move by their Gaussian conditional expectation under the 1,000-day covariance, listed as the largest implied moves; otherwise only the named currencies move. Shocks are quoted against USD, so a conditional move partly expresses broad USD strength or weakness.

| scenario | kind | largest move | others propagated | largest implied moves | net | net of hedges |
|---|---|---|---|---|---|---|
| CHF floor removed, Jan 2015 | historical | CHF +18.1% | no |  | 1.1 | -1.3 |
| Brexit vote, Jun 2016 | historical | GBP -11.3% | no |  | -5.9 | -2.0 |
| Dash for dollars, Mar 2020 | historical | MXN -17.5% | no |  | -13.9 | -3.8 |
| USD surge, Aug-Sep 2022 | historical | GBP -13.3% | no |  | -11.6 | -1.8 |
| Taper tantrum, May-Aug 2013 | historical | INR -16.7% | no |  | -7.0 | -6.2 |
| USD +10% against all | hypothetical | EUR -10.0% | no |  | -18.4 | -4.9 |
| EM selloff (BRL, MXN -15%, INR -10%) | hypothetical | MXN -15.0% | no |  | -8.2 | -5.5 |
| EM selloff (BRL, MXN -15%, INR -10%) | hypothetical | MXN -15.0% | yes | AUD -10.0%, EUR -7.1%, GBP -6.8% | -15.9 | -5.8 |
| EUR -10% | hypothetical | EUR -10.0% | no |  | -3.1 | -0.9 |
| EUR -10% | hypothetical | EUR -10.0% | yes | AUD -9.1%, CHF -8.8%, GBP -8.4% | -12.4 | -2.0 |
| JPY +10% | hypothetical | JPY +10.0% | no |  | 1.6 | -0.5 |
| JPY +10% | hypothetical | JPY +10.0% | yes | CHF +4.6%, AUD +3.5%, EUR +3.5% | 5.9 | 0.1 |

## Cost of risk reduction: the frontier and the chosen point

The frontier traces the minimum expected hedging cost (carry plus spread, per year) for every ES budget from zero (full hedge) to the unhedged ES. A full hedge costs USD 1.58m a year for zero residual ES, while the recommended programme at the USD 4m budget costs USD -1.06m a year (negative = the programme earns carry; the frontier curve is traced without turnover penalties). Beyond a budget of about USD 7.12m the constraint stops binding and the policy is simply 'hedge every currency whose forward earns carry', which is the cheapest book regardless of risk. Reference policies at today's exposures:

| policy | residual ES (USD m) | expected cost (USD m / yr, + = cost) |
|---|---|---|
| unhedged | 10.86 | 0.00 |
| legacy 50% | 4.20 | 1.02 |
| full hedge | 0.00 | 1.58 |
| optimizer | 4.00 | -1.06 |

![cost-risk frontier](figures/hedge_frontier.png)

The optimizer is a convex programme (linear cost, ES of a linear book under an elliptical distribution is a norm of an affine function of the ratios) solved with SLSQP. A 10 bp penalty on the change in notional since the previous month is added to the objective as a preference for a stable programme; it reduces month-to-month swings in the ratios without measurably changing P&L, volatility or cost (ADR-0012).

## Out-of-sample policy performance, 2015 to the present

Walk-forward backtest, monthly rebalance from 2015-01-01, one-month forwards priced by covered interest parity at each origin, hedging the median forecast averaged over the month each forward covers; P&L marked on the actual daily exposure path with forward mark-to-market, carry accrual and spread (ADR-0013). No look-ahead: covariance, tail index, rates and forecasts use data up to the origin only.

| policy | P&L vol / yr | total P&L | hedging cost / yr (+ = cost) | max drawdown | worst month | months loss > ex-ante VaR | months losing > USD 4m | share of months budget binds |
|---|---|---|---|---|---|---|---|---|
| unhedged | 10.0 | -31.7 | 0.0 | -36.3 | -7.2 | 3 | 13 | 0.00 |
| legacy 50% | 5.3 | -27.2 | 1.3 | -27.9 | -3.8 | 4 | 0 | 0.00 |
| full hedge | 2.4 | -23.6 | 2.5 | -24.3 | -3.2 | 82 | 0 | 0.00 |
| optimizer | 4.6 | -9.8 | -0.9 | -18.4 | -5.0 | 5 | 1 | 0.59 |

USD m. Hedging cost is carry plus bid-ask spread per year, positive when the hedges cost money, the same convention as the frontier above. Months losing more than the budget is a plain loss frequency, comparable across policies; the model test is the count of months beyond each policy's own ex-ante 99% VaR, about 1% of months if the model is right. A full hedge of the forecast has no ex-ante risk in the model, so every month it loses counts: its risk is all forecast error.

Mean optimizer hedge ratio over the backtest: EUR 1.00, GBP 1.00, CAD 1.00, JPY 0.94, AUD 0.97, CHF 0.99, MXN 0.19, BRL 0.09, INR 0.00, SGD 0.98.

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
| 2025 | 14.5 | 5.8 | -3.1 | 4.8 | 0 |
| 2026 | -12.4 | -8.2 | -5.2 | -5.6 | 0 |

![monthly P&L distribution by policy](figures/policy_monthly_pnl.png)

## What this model does not know

* **The business is synthetic.** Volumes, settlement lags, payout cadences and the 2020 regimes are stylized and calibrated only to public retail-sales seasonality (ADR-0008). The *method* transfers to a real book; the numbers do not.
* **The ES budget covers the hedged forecast exposure only.** Forecast error and intra-month exposure variation are outside it: the model sees no risk in a full hedge of the forecast, yet that policy keeps USD 2.4m of annual P&L volatility (ADR-0013). Its monthly loss exceeded its own ex-ante 99% VaR in 5 of 144 months, against about 1.4 expected if the risk model is right: too many (binomial p = 0.015). The monthly VaR covers the hedged forecast exposure only, so forecast error and intra-month exposure swings add risk it does not count. A budget meant to bound realized monthly loss would need to be set lower, or the policy would need an intra-month adjustment rule (backlog B17).
* **Forecast intervals are too narrow.** The nominal 95% band covers 85% at the 21-day horizon (ADR-0011, backlog B16). The policy uses the median, so this affects the risk statement, not the hedge sizes. Its skill is flattered too: the model has the generator's own terms, a correct specification a real book would not hand it.
* **Carry is an expected cost under a random-walk spot.** Realized hedging cost in the backtest includes the spot move and can have either sign; the carry signal itself is not a forecast of returns (hedging primer, section 3).
* **Economic exposure, not accounting exposure.** The hedge is sized on the consolidated net position per currency. Transaction exposure (an entity's balances in a foreign currency, remeasured through earnings) and translation exposure (a subsidiary's position in its own currency, which moves equity on consolidation) are netted, so the programme protects the USD value of the group, not reported earnings (methodology 4.5, backlog B21).
* **Forwards only.** No options, no cross-currency basis, no NDF basis for BRL and INR; one-way spreads are stylized round numbers from `config/hedge.yaml` (hedging primer, section 5; backlog B3, B4, B18).
* **Forwards are priced off central-bank policy rates**, the ECB deposit rate for the euro area, so carry ignores rate changes expected within the month; one- and three-month OIS rates would be better but are not freely available. The SGD rate is a flagged USD proxy, so SGD carry is zero by construction (ADR-0015, backlog B1, B2).
* **Coverage is tested at one day.** The 21-day ES is a scaled one-day model; the overlapping-window tests at longer horizons have too little power to be decisive (ADR-0010, backlog B11).
* **One risk model inside the optimizer.** The Student-t, EWMA 0.94 model was selected pre-OOS on 2012-2014 via FZ0 loss but fails the 2015-2026 backtest on clustered exceptions. The engine reports every model so the choice can be revisited.
* **Fixing-time mismatches** between sources (noon New York, 14:15 CET, Bank of Canada daily average) are reconciled within tolerance, not modelled (ADR-0005).
* **Weekday calendar, no holidays**, for settlement and payouts (backlog B9).

## Reproducing this report

```bash
uv sync --all-groups
uv run fxrisk all      # fetch (cache) -> quality -> flows -> exposure -> forecast -> backtest -> hedge -> risk -> report
```

Every number above is read from the DuckDB tables the stages write (`data/fxrisk.duckdb`); `fxrisk report` recomputes nothing. Inputs: `config/flows.yaml` (the stylized business), `config/hedge.yaml` (budget, costs, policies), `data/cache/` (market data with provenance in `manifest.json`). Methods: `docs/methodology.md`; decisions: `docs/decisions/`; instrument mechanics: `docs/hedging-primer.md`. Package version 0.1.0.

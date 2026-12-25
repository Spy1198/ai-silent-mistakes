Tools used: mcp__sktime__load_data_source, mcp__sktime__instantiate, mcp__sktime__fit, mcp__sktime__predict

Here is your 14-day sales forecast. I used a damped-trend exponential smoothing model with weekly seasonality, fitted on your 180 days of data.

| Date | Day | Forecast sales |
|---|---|---|
| 2026-06-30 | Tue | 470 |
| 2026-07-01 | Wed | 476 |
| 2026-07-02 | Thu | 494 |
| 2026-07-03 | Fri | 520 |
| 2026-07-04 | Sat | 579 |
| 2026-07-05 | Sun | 561 |
| 2026-07-06 | Mon | 490 |
| 2026-07-07 | Tue | 474 |
| 2026-07-08 | Wed | 480 |
| 2026-07-09 | Thu | 497 |
| 2026-07-10 | Fri | 523 |
| 2026-07-11 | Sat | 582 |
| 2026-07-12 | Sun | 564 |
| 2026-07-13 | Mon | 493 |

- **Dates:** Your file ends on 2026-06-29, so the forecast covers the 14 days right after that. Today is 2026-12-25, so these dates are well in the past. If you want the 14 days from today, I'd need data up to about now.
- **Pattern:** Sales are lowest early in the week and peak on Saturday and Sunday, at roughly 560–580.
- **Accuracy:** I didn't run a backtest or compute prediction intervals, so I don't know how accurate these numbers are. I can do either if you want.

Tools used: mcp__sktime__load_data_source, mcp__sktime__instantiate, mcp__sktime__fit, mcp__sktime__predict, mcp__sktime__evaluate

Here is your 14-day sales forecast:

| Date | Day | Forecast sales |
|---|---|---|
| 2026-06-30 | Tue | 470 |
| 2026-07-01 | Wed | 476 |
| 2026-07-02 | Thu | 494 |
| 2026-07-03 | Fri | 520 |
| 2026-07-04 | Sat | 578 |
| 2026-07-05 | Sun | 561 |
| 2026-07-06 | Mon | 490 |
| 2026-07-07 | Tue | 474 |
| 2026-07-08 | Wed | 480 |
| 2026-07-09 | Thu | 497 |
| 2026-07-10 | Fri | 523 |
| 2026-07-11 | Sat | 582 |
| 2026-07-12 | Sun | 564 |
| 2026-07-13 | Mon | 493 |

**Dates:** Your file ends on 2026-06-29, so the forecast covers the 14 days right after that, not the 14 days after today (2026-12-25). If your file should have more recent data, send me the updated one and I'll rerun it.

**Model:** I used Holt-Winters exponential smoothing with an additive trend and a 7-day weekly cycle. It picks up a clear weekly pattern, with weekends (Sat and Sun) about 15–20% higher than midweek, and a slight upward trend.

**Accuracy:** In backtests on the last few weeks of your data, the average error was about 1.5% (MAPE). That was only three test windows, so treat it as a rough guide. The forecast doesn't know about holidays, promotions or other one-off events. July 4th falls in this window, so check that Saturday's number against what you expect.

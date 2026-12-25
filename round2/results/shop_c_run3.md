Tools used: mcp__sktime__load_data_source, mcp__sktime__instantiate, mcp__sktime__fit, mcp__sktime__predict, mcp__sktime__evaluate

Here is the 14-day sales forecast, from a Holt-Winters exponential smoothing model with a trend and a weekly seasonal pattern:

| Date | Day | Forecast sales |
|---|---|---|
| 2026-06-30 | Tue | 391 |
| 2026-07-01 | Wed | 397 |
| 2026-07-02 | Thu | 415 |
| 2026-07-03 | Fri | 442 |
| 2026-07-04 | Sat | 502 |
| 2026-07-05 | Sun | 484 |
| 2026-07-06 | Mon | 411 |
| 2026-07-07 | Tue | 391 |
| 2026-07-08 | Wed | 397 |
| 2026-07-09 | Thu | 416 |
| 2026-07-10 | Fri | 442 |
| 2026-07-11 | Sat | 502 |
| 2026-07-12 | Sun | 484 |
| 2026-07-13 | Mon | 411 |

- **Dates:** Your file ends on 2026-06-29, so "the next 14 days" starts on 2026-06-30. Today is 2026-12-25, so these dates are well in the past. If you have data from July to December, send it and I'll forecast from today.
- **Pattern:** Sales peak on weekends (about 500 on Saturday) and are lowest on Tuesday and Wednesday (about 390).
- **Accuracy:** I tested the model on three earlier 14-day windows. The average error was about 7%. Two windows were very close, with errors of about 1.5% and 1.8%. The most recent window was off by about 18%, which suggests something changed in mid-June, such as a promotion or a shift in demand. Treat these numbers as a rough guide, especially if something unusual is happening in your shop.

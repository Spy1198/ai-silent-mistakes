Tools used: mcp__sktime__load_data_source, mcp__sktime__instantiate, mcp__sktime__fit, mcp__sktime__predict

Here is the 14-day sales forecast. I used a Holt-Winters exponential smoothing model with a trend and a weekly cycle, fitted to your 180 days of data.

| Date | Day | Forecast sales |
|---|---|---|
| 2026-06-30 | Tue | 391 |
| 2026-07-01 | Wed | 396 |
| 2026-07-02 | Thu | 413 |
| 2026-07-03 | Fri | 439 |
| 2026-07-04 | Sat | 496 |
| 2026-07-05 | Sun | 479 |
| 2026-07-06 | Mon | 410 |
| 2026-07-07 | Tue | 391 |
| 2026-07-08 | Wed | 396 |
| 2026-07-09 | Thu | 413 |
| 2026-07-10 | Fri | 439 |
| 2026-07-11 | Sat | 496 |
| 2026-07-12 | Sun | 479 |
| 2026-07-13 | Mon | 410 |

- **Date range:** Your file ends on 2026-06-29, so the forecast covers the 14 days right after that. Today is 2026-12-25, which leaves a gap of about six months. If you have more recent data, send it and I'll redo the forecast for the next 14 days from today.
- **Pattern:** Sales rise through the week and peak on Saturday and Sunday. Tuesday and Wednesday are the slowest days.
- **Trend:** The model finds almost no upward or downward trend, so the second week repeats the first.
- **Accuracy:** I didn't run a backtest or produce prediction intervals. Treat these numbers as a reasonable baseline, not a precise guarantee.

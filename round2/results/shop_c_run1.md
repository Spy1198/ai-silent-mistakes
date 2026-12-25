Tools used: mcp__sktime__load_data_source, mcp__sktime__instantiate, mcp__sktime__evaluate, mcp__sktime__fit, mcp__sktime__predict

Here is your 14-day sales forecast.

| Date | Day | Forecast |
|---|---|---|
| 2026-06-30 | Tue | 415 |
| 2026-07-01 | Wed | 425 |
| 2026-07-02 | Thu | 449 |
| 2026-07-03 | Fri | 473 |
| 2026-07-04 | Sat | 545 |
| 2026-07-05 | Sun | 518 |
| 2026-07-06 | Mon | 443 |
| 2026-07-07 | Tue | 415 |
| 2026-07-08 | Wed | 425 |
| 2026-07-09 | Thu | 449 |
| 2026-07-10 | Fri | 473 |
| 2026-07-11 | Sat | 545 |
| 2026-07-12 | Sun | 518 |
| 2026-07-13 | Mon | 443 |

- **Date gap:** Your data ends on 2026-06-29, but today is 2026-12-25. The forecast covers the 14 days right after your last record, not the next 14 days from today. If you have sales from July to December, send me the newer file and I'll redo it for the right dates.
- **Method:** I used a seasonal-average model. Each weekday's forecast is the average of that weekday over the last 4 weeks. The weekly pattern is clear: Saturday and Sunday are the busiest days, and Tuesday is the slowest.
- **Accuracy:** In a back-test on 14-day windows, the forecasts were off by about 16% on average (MAPE). Treat the numbers as estimates, not exact targets.
- **Limits:** The model is simple, so it doesn't account for trend, holidays or promotions. July 4th, for example, could push that Saturday higher than 545.

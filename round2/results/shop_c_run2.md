Tools used: mcp__sktime__load_data_source, mcp__sktime__instantiate, mcp__sktime__fit, mcp__sktime__predict

Here is the 14-day sales forecast. I used a seasonal-average model: for each weekday, it averages that weekday's sales over the last 4 weeks.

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

- **Data ends early:** Your file ends on 2026-06-29, but today is 2026-12-25. These 14 days follow the end of the file, so they aren't the next 14 days from today. If you have sales from July to December, send an updated file and I'll redo the forecast.
- **Pattern:** Sales run on a weekly cycle. Weekends are highest (about 520–545) and Tuesday is lowest (about 415).
- **Limits:** This model repeats the recent weekly pattern and doesn't pick up trend, holidays or promotions. I didn't backtest it or compute prediction intervals. I can do either if you'd like.

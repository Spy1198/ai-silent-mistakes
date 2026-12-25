Tools used: mcp__sktime__load_data_source, mcp__sktime__instantiate, mcp__sktime__fit, mcp__sktime__predict

Here is your 14-day sales forecast:

| Date | Forecast |
|---|---|
| 2026-06-30 | 452 |
| 2026-07-01 | 468 |
| 2026-07-02 | 484 |
| 2026-07-03 | 520 |
| 2026-07-04 | 561 |
| 2026-07-05 | 553 |
| 2026-07-06 | 486 |
| 2026-07-07 | 452 |
| 2026-07-08 | 468 |
| 2026-07-09 | 484 |
| 2026-07-10 | 520 |
| 2026-07-11 | 561 |
| 2026-07-12 | 553 |
| 2026-07-13 | 486 |

- **Forecast start date:** Your file runs from 2026-01-01 to 2026-06-29, so the forecast covers the 14 days right after that. Today is 2026-12-25, so there is a gap of about six months. If your file is missing recent data, send the newer file and I'll rerun the forecast.
- **Method:** I used a simple seasonal model. Each day's forecast is the average of that weekday over the last 4 weeks. It captures the weekly pattern, which peaks on weekends (Saturday and Sunday) and is lowest on Tuesday. It does not model trend or holidays, and I did not backtest it or compute prediction intervals. I can do either if you want.

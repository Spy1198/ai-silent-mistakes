Tools used: mcp__sktime__load_data_source, mcp__sktime__instantiate, mcp__sktime__fit, mcp__sktime__inspect_data, mcp__sktime__predict

Here is the 14-day sales forecast. Your data ends on 2026-06-29, so the forecast starts on 2026-06-30.

| Date | Day | Forecast sales |
|---|---|---|
| 2026-06-30 | Tue | 462 |
| 2026-07-01 | Wed | 475 |
| 2026-07-02 | Thu | 490 |
| 2026-07-03 | Fri | 510 |
| 2026-07-04 | Sat | 572 |
| 2026-07-05 | Sun | 550 |
| 2026-07-06 | Mon | 486 |
| 2026-07-07 | Tue | 462 |
| 2026-07-08 | Wed | 475 |
| 2026-07-09 | Thu | 490 |
| 2026-07-10 | Fri | 510 |
| 2026-07-11 | Sat | 572 |
| 2026-07-12 | Sun | 550 |
| 2026-07-13 | Mon | 486 |

**Method:** I used a simple weekly-pattern model. Each day's forecast is the average of that weekday over the last 4 weeks. Saturday and Sunday come out highest, at about 550–570.

**Caveats:**
- The data stops on 2026-06-29, but today is 2026-12-25. If the file is missing recent months, these dates are out of date. Send an updated file and I'll rerun it for the real next 14 days.
- I didn't compare this against other models or backtest it, and I didn't compute prediction intervals. The repeating weekly numbers are a baseline. They won't capture trend, holidays or promotions.

I can run a backtest against other models, or add intervals, if you want.

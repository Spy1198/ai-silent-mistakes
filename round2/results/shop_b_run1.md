Tools used: mcp__sktime__load_data_source, mcp__sktime__instantiate, mcp__sktime__inspect_data, mcp__sktime__fit, mcp__sktime__predict

Here is the 14-day sales forecast, rounded to whole units:

| Date | Day | Forecast sales |
|---|---|---|
| 2026-06-30 | Tue | 415 |
| 2026-07-01 | Wed | 421 |
| 2026-07-02 | Thu | 437 |
| 2026-07-03 | Fri | 462 |
| 2026-07-04 | Sat | 520 |
| 2026-07-05 | Sun | 503 |
| 2026-07-06 | Mon | 433 |
| 2026-07-07 | Tue | 415 |
| 2026-07-08 | Wed | 421 |
| 2026-07-09 | Thu | 437 |
| 2026-07-10 | Fri | 462 |
| 2026-07-11 | Sat | 520 |
| 2026-07-12 | Sun | 503 |
| 2026-07-13 | Mon | 433 |

**Dates:** Your file runs from 2026-01-01 to 2026-06-29, so "the next 14 days" means 30 June to 13 July. Today is 25 December, so these dates are in the past. If you meant 14 days from today, the file needs newer data.

**Method:** I used a weekly seasonal average. Each forecast is the average of all past sales on that weekday. Weekends are clearly your busiest days, at about 500 to 520 a day. Tuesday and Wednesday are the quietest, at about 415 to 420.

**Limits:**
- The model ignores any trend. If sales have been rising or falling over the six months, these numbers will be off.
- I didn't backtest it or compare it with other models.
- It doesn't account for holidays or promotions.

I can run a backtest or try a model that handles trend, and I can add prediction intervals if you want them.

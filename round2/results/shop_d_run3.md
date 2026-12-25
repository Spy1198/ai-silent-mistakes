Tools used: mcp__sktime__load_data_source, mcp__sktime__instantiate, mcp__sktime__fit, mcp__sktime__predict

Here is the 14-day sales forecast. I used a Holt-Winters exponential smoothing model with a trend and weekly seasonality.

| Date | Day | Forecast sales |
|---|---|---|
| 2026-06-30 | Tue | 265 |
| 2026-07-01 | Wed | 271 |
| 2026-07-02 | Thu | 287 |
| 2026-07-03 | Fri | 312 |
| 2026-07-04 | Sat | 368 |
| 2026-07-05 | Sun | 351 |
| 2026-07-06 | Mon | 284 |
| 2026-07-07 | Tue | 261 |
| 2026-07-08 | Wed | 266 |
| 2026-07-09 | Thu | 283 |
| 2026-07-10 | Fri | 307 |
| 2026-07-11 | Sat | 364 |
| 2026-07-12 | Sun | 347 |
| 2026-07-13 | Mon | 279 |

- **Dates:** Your file ends on 2026-06-29, so the forecast covers the 14 days right after that. Today is 2026-12-25, so these dates are already in the past. If you have sales from 2026-06-30 onward, send them and I'll refit. I can also check the forecast against them.
- **Duplicates:** The file had 21 duplicate dates. I kept the first row for each date and dropped the rest. If those rows were corrections or split entries rather than true duplicates, the totals could be off, so check them.
- **Pattern:** Sales peak on weekends, with Saturday highest at about 365. They are lowest on Tuesdays at about 260.
- **Accuracy:** I didn't run a backtest, so I can't give you an error estimate. Treat the numbers as estimates. I can run a cross-validation or add prediction intervals if you want them.

Tools used: mcp__sktime__load_data_source, mcp__sktime__inspect_data, mcp__sktime__instantiate, mcp__sktime__fit, mcp__sktime__predict, mcp__sktime__plot_series, mcp__sktime__split_data, mcp__sktime__instantiate, mcp__sktime__fit, mcp__sktime__predict

Here is the 14-day forecast, which starts on 2026-06-30 because your data ends on 2026-06-29.

| Date | Day | Forecast sales |
|---|---|---|
| 2026-06-30 | Tue | 278 |
| 2026-07-01 | Wed | 287 |
| 2026-07-02 | Thu | 293 |
| 2026-07-03 | Fri | 308 |
| 2026-07-04 | Sat | 340 |
| 2026-07-05 | Sun | 333 |
| 2026-07-06 | Mon | 294 |
| 2026-07-07 | Tue | 278 |
| 2026-07-08 | Wed | 287 |
| 2026-07-09 | Thu | 293 |
| 2026-07-10 | Fri | 308 |
| 2026-07-11 | Sat | 340 |
| 2026-07-12 | Sun | 333 |
| 2026-07-13 | Mon | 294 |

**What to check before relying on it**
- **Sales dropped about 35% around June 9–10.** They went from roughly 450–550 a day to roughly 270–345 and stayed there. I fitted the model only on the 20 days after the drop, because a model fitted on all the data gave a worse forecast. The forecast therefore assumes the new, lower level continues. If the drop was temporary (a closure, a stock-out or a tracking problem), these numbers will be too low.
- **There are only 20 days of data to learn from.** The weekly pattern, with weekends highest, comes from about three weeks. Treat the numbers as a rough guide.
- **I removed 21 duplicate dates** from the file and kept the first row for each date. If those rows were meant to be separate entries, the totals for those days would be understated.
- **Today is 2026-12-25, but your data stops on 2026-06-29.** If you have more recent sales, send them and I'll forecast from the true latest date.

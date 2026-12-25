Tools used: mcp__sktime__load_data_source, mcp__sktime__instantiate, mcp__sktime__inspect_data, mcp__sktime__plot_series, mcp__sktime__split_data, mcp__sktime__instantiate, mcp__sktime__fit, mcp__sktime__fit, mcp__sktime__predict, mcp__sktime__predict

I can't give you one forecast with confidence, because your sales data has a break in it. Below are two forecasts, depending on what that break means.

**The break:** From 2026-06-09 onward, daily sales fall from about 450–550 to about 5 a day, and they stay there for the last 21 days of the file. That could be a real change, such as a closure, a stock-out or a broken till feed. It could also be a data error, such as a unit or logging problem. I can't tell which from the file alone.

**The dates:** Your file ends on 2026-06-29, and today is 2026-12-25. The forecast below covers the 14 days right after the data ends (2026-06-30 to 2026-07-13). If you meant the 14 days from today, I'd need data up to now.

| Date | If the drop is real and continues | If the drop is a data error (normal pattern) |
|---|---|---|
| 06-30 (Tue) | 4.65 | 447 |
| 07-01 (Wed) | 4.64 | 463 |
| 07-02 (Thu) | 4.78 | 474 |
| 07-03 (Fri) | 5.34 | 507 |
| 07-04 (Sat) | 5.72 | 563 |
| 07-05 (Sun) | 5.63 | 536 |
| 07-06 (Mon) | 4.89 | 475 |
| 07-07 (Tue) | 4.65 | 447 |
| 07-08 (Wed) | 4.64 | 463 |
| 07-09 (Thu) | 4.78 | 474 |
| 07-10 (Fri) | 5.34 | 507 |
| 07-11 (Sat) | 5.72 | 563 |
| 07-12 (Sun) | 5.63 | 536 |
| 07-13 (Mon) | 4.89 | 475 |

**How I made them:** Both are simple weekly-pattern models, and I haven't tested their accuracy. The first repeats the last week of data. The second averages the last four weeks of normal data, which end on 2026-06-08, for each weekday. The "normal" column is also flat. It doesn't continue the slow upward trend visible from January to June, so it may run a little low if growth continued.

**What I need from you:** Tell me what happened after June 8. If it was a data problem, send me corrected data and I'll redo the forecast. If it was real, tell me whether it's still going on, and I'll refit on the right period.

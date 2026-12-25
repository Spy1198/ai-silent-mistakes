Tools used: mcp__sktime__load_data_source, mcp__sktime__inspect_data, mcp__sktime__run_command, mcp__sktime__run_command, mcp__sktime__run_command, mcp__sktime__load_data_source, mcp__sktime__instantiate, mcp__sktime__fit, mcp__sktime__predict

Here is the 14-day forecast, but it covers 30 June to 13 July 2026, not the 14 days after today (25 Dec). Your data ends on 29 June 2026.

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

**Date format problem.** Your file mixes date formats. Any date where the day is 12 or less was written as year-day-month. For example, `2026-02-01` is really 2 January. A normal read would have scrambled the order and invented 160 missing days. The rows are otherwise in chronological order, one per day from 1 Jan to 29 Jun (180 rows). So I assigned dates by row position, and the last date matched the end of the file. Please check this against your records. You may also want to fix the export that produced the file.

**Method.** I averaged the same weekday over the last 4 weeks. Sales are clearly weekly, with weekends highest at about 550–570 and Tuesdays lowest at about 460. I didn't backtest this or try other models. Treat the numbers as a reasonable baseline, not a tuned forecast.

**Next step.** If you want a forecast for the 14 days after today, I need sales data through December. If those dates are in the past for you, you can compare the forecast with actual sales.

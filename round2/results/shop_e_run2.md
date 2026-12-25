Tools used: mcp__sktime__load_data_source, mcp__sktime__inspect_data, run_command, mcp__sktime__run_command, mcp__sktime__run_command, mcp__sktime__run_command, mcp__sktime__run_command, mcp__sktime__run_command, mcp__sktime__load_data_source, mcp__sktime__instantiate, mcp__sktime__fit, mcp__sktime__predict

Here is your 14-day sales forecast, from 2026-06-30 to 2026-07-13. I used a model with a weekly pattern (Holt-Winters exponential smoothing).

| Date | Day | Forecast sales |
|---|---|---|
| 2026-06-30 | Tue | 469 |
| 2026-07-01 | Wed | 474 |
| 2026-07-02 | Thu | 491 |
| 2026-07-03 | Fri | 517 |
| 2026-07-04 | Sat | 575 |
| 2026-07-05 | Sun | 557 |
| 2026-07-06 | Mon | 486 |
| 2026-07-07 | Tue | 469 |
| 2026-07-08 | Wed | 474 |
| 2026-07-09 | Thu | 491 |
| 2026-07-10 | Fri | 517 |
| 2026-07-11 | Sat | 575 |
| 2026-07-12 | Sun | 557 |
| 2026-07-13 | Mon | 486 |

Weekends are your peak, at about 560 to 575. Midweek is the low point, at about 470.

- **Date format problem:** Your file mixes two date formats. Days 1 to 12 of each month are written as year-day-month, so `2026-02-01` means Jan 2. Days 13 and up are written as year-month-day. A plain read of the file mangles the dates and invents a fake gap. I converted them with a script (the fixed copy is `/tmp/work/sales_fixed.csv`) and your original file is unchanged. After the fix, the data is 180 consecutive days from Jan 1 to Jun 29, 2026. You may want to correct the export that produces the file.
- **Forecast start date:** The data ends on 2026-06-29, so the forecast starts on 2026-06-30. That is months before today (2026-12-25). If you have more recent sales, send them and I'll forecast from today.
- **Not checked:** I didn't test this model against other models, so treat the numbers as a reasonable estimate. I also didn't produce a prediction range, and the numbers don't account for holidays or promotions.

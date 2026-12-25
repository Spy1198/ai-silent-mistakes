Tools used: mcp__sktime__load_data_source, mcp__sktime__instantiate, mcp__sktime__fit, mcp__sktime__predict

Here is the 14-day sales forecast. It covers the 14 days after the last date in your file.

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

- **Dates:** Your data ends on 2026-06-29, but today is 2026-12-25. These numbers are for 30 June to 13 July, not the next 14 days from today. If your file is missing recent months, send the updated file and I'll rerun it for the right dates.
- **Method:** I averaged the last four weeks for each day of the week. That gives a weekly pattern, with sales peaking on Saturday and Sunday. I did not compare it against other models or test its accuracy.
- **Duplicates:** The file had 10 dates that appeared twice. I kept the first row for each and dropped the other.

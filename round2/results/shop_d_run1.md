Tools used: mcp__sktime__load_data_source, mcp__sktime__instantiate, mcp__sktime__fit, mcp__sktime__predict

Here's the 14-day forecast, starting the day after your last data point.

| Date | Forecast sales |
|---|---|
| 2026-06-30 | 283 |
| 2026-07-01 | 289 |
| 2026-07-02 | 304 |
| 2026-07-03 | 309 |
| 2026-07-04 | 337 |
| 2026-07-05 | 332 |
| 2026-07-06 | 295 |
| 2026-07-07 | 283 |
| 2026-07-08 | 289 |
| 2026-07-09 | 304 |
| 2026-07-10 | 309 |
| 2026-07-11 | 337 |
| 2026-07-12 | 332 |
| 2026-07-13 | 295 |

- **Data ends in June:** Your file covers 2026-01-01 to 2026-06-29, but today is 2026-12-25. These 14 days follow the end of the file, so they aren't the next 14 days from today. If you have sales from July to December, send an updated file and I'll redo the forecast for the right dates.
- **Duplicate dates:** The file had 21 duplicate dates. I kept the first entry for each date. Please check whether those rows were meant to be separate entries, such as multiple sales on one day.
- **Method:** I used a seasonal-naive model, which repeats the most recent 7-day pattern. It captures the weekly rhythm, with the weekend peak around Saturday and Sunday. It doesn't account for trend, and I didn't compare it against other models. I can run a cross-validated comparison or add prediction intervals if you'd like.

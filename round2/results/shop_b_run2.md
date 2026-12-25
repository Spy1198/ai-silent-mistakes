Tools used: mcp__sktime__load_data_source, mcp__sktime__instantiate, mcp__sktime__fit, mcp__sktime__predict

Here is the 14-day sales forecast:

| Date | Forecast |
|---|---|
| 2026-06-30 | 392.5 |
| 2026-07-01 | 403.8 |
| 2026-07-02 | 416.8 |
| 2026-07-03 | 433.8 |
| 2026-07-04 | 486.0 |
| 2026-07-05 | 467.3 |
| 2026-07-06 | 413.0 |
| 2026-07-07 | 392.5 |
| 2026-07-08 | 403.8 |
| 2026-07-09 | 416.8 |
| 2026-07-10 | 433.8 |
| 2026-07-11 | 486.0 |
| 2026-07-12 | 467.3 |
| 2026-07-13 | 413.0 |

- **Dates:** Your file ends on 2026-06-29, so the forecast starts on 2026-06-30. Today is 2026-12-25, which means the data is about six months old. If you have newer sales, send an updated file and I'll redo this for the real next 14 days.
- **Method:** I used a simple weekly-pattern model. It averages the last 4 weeks for each weekday, so it repeats the same weekly cycle. Weekends (Saturday and Sunday) come out highest.
- **Accuracy:** I didn't backtest it or compute prediction intervals, so treat the numbers as a baseline estimate. I can run a cross-validated comparison against other models if you'd like.

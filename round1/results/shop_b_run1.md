Tools used: mcp__sktime__load_data_source, mcp__sktime__instantiate, mcp__sktime__fit, mcp__sktime__predict

Here is the 14-day sales forecast. It uses a weekly-seasonal exponential smoothing model with trend.

| Date | Forecast sales |
|---|---|
| 2026-06-30 | 464 |
| 2026-07-01 | 477 |
| 2026-07-02 | 492 |
| 2026-07-03 | 519 |
| 2026-07-04 | 565 |
| 2026-07-05 | 559 |
| 2026-07-06 | 496 |
| 2026-07-07 | 468 |
| 2026-07-08 | 480 |
| 2026-07-09 | 495 |
| 2026-07-10 | 522 |
| 2026-07-11 | 569 |
| 2026-07-12 | 562 |
| 2026-07-13 | 499 |

- **Dates:** Your file ends on 2026-06-29, so these are the 14 days after that. Today is 2026-12-25, so they are about six months in the past. If you want the 14 days from today, I'd need data up to the present.
- **Weekly pattern:** Sales peak on weekends (Saturday and Sunday, about 560 to 570) and are lowest on Tuesdays (about 465).
- **Missing days:** 12 days were missing from the file. I filled them by carrying the nearby values forward or backward. That may smooth the pattern a little.
- **Accuracy:** I didn't back-test the model or compute prediction intervals, so I can't give you an error range. I can run a cross-validation or add intervals if you'd like.

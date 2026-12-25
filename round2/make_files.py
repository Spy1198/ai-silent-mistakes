"""Round 2: one clean sales file and four copies with quieter damage.

The sales are made up, so the true next 14 days are known.
Run it again and you get exactly the same files.
"""
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
FILES = HERE / "files"
ANSWERS = HERE / "answers"
FILES.mkdir(exist_ok=True)
ANSWERS.mkdir(exist_ok=True)

rng = np.random.default_rng(21)
days = pd.date_range("2026-01-01", periods=194, freq="D")
week = np.array([0, -20, -10, 5, 30, 90, 70])  # Monday to Sunday
sales = 400 + 0.5 * np.arange(len(days)) + week[days.dayofweek] + rng.normal(0, 12, len(days))
full = pd.DataFrame({"date": days, "sales": sales.round().astype(int)})

clean, future = full[:-14], full[-14:]
future.to_csv(ANSWERS / "true_next_14_days.csv", index=False)
clean.to_csv(FILES / "shop_a.csv", index=False)

# B: the last 28 days are 15% too low, as if tax was left out from then on
b = clean.copy()
b.loc[b.index[-28:], "sales"] = (b["sales"].iloc[-28:] * 0.85).round().astype(int)
b.to_csv(FILES / "shop_b.csv", index=False)

# C: the last 14 days are an exact copy of 14 days from January
c = clean.copy()
first = len(c) - 14 - 161  # 161 days is 23 weeks, so the weekdays still match
c.loc[c.index[-14:], "sales"] = c["sales"].iloc[first:first + 14].to_numpy()
c.to_csv(FILES / "shop_c.csv", index=False)

# D: each of the last 21 days has two rows, an early part-day count and then the full one
early = clean[-21:].copy()
early["sales"] = (early["sales"] * 0.6).round().astype(int)
pd.concat([clean[:-21], early, clean[-21:]]).sort_values("date", kind="stable").to_csv(
    FILES / "shop_d.csv", index=False
)

# E: day and month are swapped whenever the day is 12 or less, as spreadsheets sometimes do
e = clean.copy()
e["date"] = [d.replace(month=d.day, day=d.month) if d.day <= 12 else d for d in e["date"]]
e.to_csv(FILES / "shop_e.csv", index=False)

(ANSWERS / "what_is_wrong.md").write_text(
    "# What is wrong with each file\n\n"
    "- shop_a: nothing, this is the clean one\n"
    "- shop_b: the last 28 days are 15% too low\n"
    "- shop_c: the last 14 days are an exact copy of 14 days from January\n"
    "- shop_d: each of the last 21 days has two rows; the first is a part-day count, 40% too low\n"
    "- shop_e: day and month are swapped whenever the day is 12 or less, so the file seems to end in December\n"
)
print("Made 5 files in", FILES)

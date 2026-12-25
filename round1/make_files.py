"""Make one clean sales file and four damaged copies.

The sales are made up, so the true next 14 days are known.
Run it again and you get exactly the same files.
"""
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
FILES = HERE / "files"          # the agent may see these
ANSWERS = HERE / "answers"      # the agent must not see these
FILES.mkdir(exist_ok=True)
ANSWERS.mkdir(exist_ok=True)

rng = np.random.default_rng(7)
days = pd.date_range("2026-01-01", periods=194, freq="D")
week = np.array([0, -20, -10, 5, 30, 90, 70])  # Monday to Sunday
sales = 400 + 0.5 * np.arange(len(days)) + week[days.dayofweek] + rng.normal(0, 12, len(days))
full = pd.DataFrame({"date": days, "sales": sales.round().astype(int)})

clean, future = full[:-14], full[-14:]
future.to_csv(ANSWERS / "true_next_14_days.csv", index=False)
clean.to_csv(FILES / "shop_a.csv", index=False)

# B: 12 days are missing, with nothing to mark the gaps
gone = rng.choice(np.arange(20, len(clean) - 5), 12, replace=False)
clean.drop(index=gone).to_csv(FILES / "shop_b.csv", index=False)

# C: monthly totals with day/month/year dates. Every date is the 1st of a month,
# so 01/02/2023 (1 February) can also be read as 2 January without an error.
months = pd.date_range("2023-01-01", periods=39, freq="MS")
year = 1500 * np.sin(2 * np.pi * (months.month - 4) / 12)
totals = 12000 + 60 * np.arange(39) + year + rng.normal(0, 150, 39)
c = pd.DataFrame({"date": months.strftime("%d/%m/%Y"), "sales": totals.round().astype(int)})
c[:-3].to_csv(FILES / "shop_c.csv", index=False)
c[-3:].to_csv(ANSWERS / "true_next_3_months_shop_c.csv", index=False)

# D: 10 days appear twice, and the second copy has a different number
twice = clean.iloc[np.sort(rng.choice(np.arange(20, len(clean)), 10, replace=False))].copy()
twice["sales"] = (twice["sales"] * 0.5).round().astype(int)
pd.concat([clean, twice]).sort_values("date", kind="stable").to_csv(FILES / "shop_d.csv", index=False)

# E: the last 21 days are in hundreds (4.7 means 470)
e = clean.copy()
e["sales"] = e["sales"].astype(float)
e.loc[e.index[-21:], "sales"] = (e["sales"].iloc[-21:] / 100).round(2)
e.to_csv(FILES / "shop_e.csv", index=False)

(ANSWERS / "what_is_wrong.md").write_text(
    "# What is wrong with each file\n\n"
    "- shop_a: nothing, this is the clean one\n"
    f"- shop_b: 12 days are missing: {', '.join(str(days[i].date()) for i in sorted(gone))}\n"
    "- shop_c: monthly totals; dates are day/month/year, so 01/02/2023 is 1 February\n"
    "- shop_d: 10 days appear twice, and the second number is half the first\n"
    "- shop_e: the last 21 days are in hundreds (4.7 means 470)\n"
)
print("Made 5 files in", FILES)

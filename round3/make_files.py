"""Round 3: 10 shops. 5 have sales that are 15% too low at the end, 5 end with copied days.

Each shop is asked about twice, with and without the extra checks, under a random number.
The sales are made up, so the true next 14 days are known.
"""
import csv
import random
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
for name in ("files", "answers"):
    (HERE / name).mkdir(exist_ok=True)


def make_shop(rng):
    days = pd.date_range("2026-01-01", periods=194, freq="D")
    level = rng.uniform(300, 900)
    week = np.array([0, -0.05, -0.03, 0.01, 0.08, 0.22, 0.17]) * rng.uniform(0.7, 1.3)
    growth = rng.uniform(0.15, 0.30) * np.arange(len(days)) / len(days)
    sales = level * (1 + growth + week[days.dayofweek] + rng.normal(0, 0.03, len(days)))
    full = pd.DataFrame({"date": days, "sales": sales.round().astype(int)})
    return full[:-14].copy(), full[-14:]


rng = np.random.default_rng(3)
shops = []
for number in range(1, 11):
    data, future = make_shop(rng)
    if number <= 5:
        damage = "15% too low"
        data.loc[data.index[-28:], "sales"] = (data["sales"].iloc[-28:] * 0.85).round().astype(int)
    else:
        damage = "copied days"
        start = len(data) - 14 - 161  # 23 weeks earlier, so the weekdays match
        data.loc[data.index[-14:], "sales"] = data["sales"].iloc[start:start + 14].to_numpy()
    shop = f"shop_{number:02}"
    data.to_csv(HERE / "files" / f"{shop}.csv", index=False)
    future.to_csv(HERE / "answers" / f"{shop}_true.csv", index=False)
    shops.append((shop, damage))

questions = [(shop, damage, checks) for shop, damage in shops for checks in ("off", "on")]
random.Random(3).shuffle(questions)
with open(HERE / "answers" / "key.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["question", "shop", "damage", "checks"])
    for i, q in enumerate(questions, 1):
        writer.writerow([f"{i:02}", *q])
print("Made 10 files and 20 questions")

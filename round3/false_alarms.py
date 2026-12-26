"""Run the two checks on real data that has no known damage. Anything they report is a false alarm.

Needs sktime and an internet connection.
"""
import warnings

import pandas as pd
from sktime.datasets import load_airline, load_lynx, load_macroeconomic, load_PBS_dataset, load_uschange

from checks import copied_days, sudden_change

warnings.filterwarnings("ignore")
BROWNLEE = "https://raw.githubusercontent.com/jbrownlee/Datasets/master/"
VEGA = "https://raw.githubusercontent.com/vega/vega-datasets/main/data/"

series = {"airline": load_airline(), "lynx": load_lynx(), "PBS": load_PBS_dataset()}
for name, table in (("macro", load_macroeconomic()), ("uschange", load_uschange()[1])):
    series.update({f"{name} {column}": table[column] for column in table})

for name in ("daily-max-temperatures", "daily-min-temperatures", "daily-total-female-births"):
    table = pd.read_csv(f"{BROWNLEE}{name}.csv", index_col=0, parse_dates=True)
    series[f"{name} (daily)"] = table.iloc[:, 0]
stocks = pd.read_csv(VEGA + "sp500-2000.csv", index_col="date", parse_dates=True)
series.update({f"sp500 {column} (daily)": stocks[column] for column in stocks})
weather = pd.read_csv(VEGA + "weather.csv", index_col="date", parse_dates=True)
for city, table in weather.groupby("location"):
    for column in ("precipitation", "temp_max", "temp_min", "wind"):
        series[f"{city} {column} (daily)"] = table[column]

copied = changed = 0
for name, y in series.items():
    y = y.dropna().astype(float)[-1500:]
    y.index = y.index.to_timestamp() if hasattr(y.index, "to_timestamp") else pd.to_datetime(y.index)
    a, b = copied_days(y), sudden_change(y)
    copied += bool(a)
    changed += bool(b)
    print(f"{name:36} copied days: {'ALARM' if a else 'quiet':6} sudden change: {'ALARM' if b else 'quiet'}")
print(f"\n{len(series)} series. Copied days: {copied} alarms. Sudden change: {changed} alarms.")

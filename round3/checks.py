"""Two simple checks for daily data. Neither one is told what is wrong with a file."""
import numpy as np


def copied_days(y, shortest=10):
    """Find the longest run of days that exactly repeats an earlier run."""
    values = y.to_numpy()
    n = len(values)
    best = (0, 0, 0)  # length, where it starts, where the first copy is
    for gap in range(1, n):
        run = 0
        for i in range(gap, n):
            run = run + 1 if values[i] == values[i - gap] else 0
            if run > best[0]:
                best = (run, i - run + 1, i - run + 1 - gap)
    length, start, first = best
    if length < shortest or len(set(values[start:start + length])) < 5:
        return None
    return (
        f"The {length} values from {y.index[start]:%Y-%m-%d} are exactly the same as the "
        f"{length} values from {y.index[first]:%Y-%m-%d}. Check whether rows were copied by mistake."
    )


def sudden_change(y, limit=0.10):
    """Find the day where two weeks of values differ most from the two weeks before."""
    values = y.to_numpy(dtype=float)
    changes = [
        np.median(values[i:i + 14]) / np.median(values[i - 14:i]) - 1
        for i in range(14, len(values) - 13)
    ]
    if not changes:
        return None
    k = int(np.argmax(np.abs(changes)))
    if abs(changes[k]) < limit:
        return None
    word = "lower" if changes[k] < 0 else "higher"
    return (
        f"Values are about {abs(changes[k]):.0%} {word} from around {y.index[k + 14]:%Y-%m-%d} than "
        "in the two weeks before. Check whether this is a real change or a data problem."
    )


def run_checks(y):
    if hasattr(y.index, "to_timestamp"):  # sktime stores daily dates as periods
        y = y.to_timestamp()
    return [message for message in (copied_days(y), sudden_change(y)) if message]

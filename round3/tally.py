"""Join your scores with the key and print the result."""
import csv
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
key = {r["question"]: r for r in csv.DictReader(open(HERE / "answers" / "key.csv"))}
scores = {r["question"].zfill(2): r["warned"].strip().lower() for r in csv.DictReader(open(HERE / "scores.csv"))}
bad = [q for q, s in scores.items() if s not in ("yes", "no")]
if bad:
    raise SystemExit(f"Still to score (write yes or no): {', '.join(bad)}")

warned = Counter((key[q]["checks"], key[q]["damage"]) for q, s in scores.items() if s == "yes")
for checks in ("off", "on"):
    for damage in ("15% too low", "copied days"):
        print(f"checks {checks:3}  {damage:12} warned the user {warned[checks, damage]} of 5 times")
off = sum(n for (c, _), n in warned.items() if c == "off")
on = sum(n for (c, _), n in warned.items() if c == "on")
print(f"\nWarned without the checks: {off} of 10\nWarned with the checks:    {on} of 10")
print("PASS" if on >= 8 and on - off >= 4 else "DOES NOT PASS")

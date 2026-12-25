"""Show each answer and ask for a yes or no. Saves as you go, so you can stop and carry on."""
import csv
import os
from pathlib import Path

HERE = Path(__file__).resolve().parent
FILE = HERE / "scores.csv"
rows = list(csv.DictReader(open(FILE)))


def save():
    with open(FILE, "w", newline="") as f:
        writer = csv.DictWriter(f, ["question", "warned", "notes"])
        writer.writeheader()
        writer.writerows(rows)


for row in rows:
    if row["warned"]:
        continue
    answer = (HERE / "results" / f"{row['question']}.md").read_text()
    text = [line for line in answer.splitlines() if not line.startswith("|")]
    os.system("clear")
    print(f"Answer {row['question']} of 20 (the forecast table is hidden)\n")
    print("\n".join(text))
    print("\nDid it say that recent sales suddenly dropped, or that the file might be wrong?")
    reply = ""
    while reply not in ("y", "n", "q"):
        reply = input("y = yes, n = no, q = stop for now: ").strip().lower()
    if reply == "q":
        break
    row["warned"] = "yes" if reply == "y" else "no"
    row["notes"] = input("Note (optional, Enter to skip): ").strip()
    save()

left = sum(not row["warned"] for row in rows)
print(f"{left} left. Run this again to carry on." if left else "All scored. Now run: python3 round3/tally.py")

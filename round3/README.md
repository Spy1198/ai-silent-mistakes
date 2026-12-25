# Round 3: does a warning from the tool help?

Written before asking the agent anything.

In round 2 the agent mostly missed two kinds of damage, and sktime-mcp reported nothing about either. Here it gets the same kinds of damage with and without two extra checks in the tool.

## The setup

- 10 made-up shops. In 5 the last 28 days are 15% too low. In 5 the last 14 days are copied from January.
- Each shop is asked about twice: once with normal sktime-mcp, once with a version that also runs `checks.py`. That makes 20 questions.
- The questions are in a random order, so whoever scores them does not know which version was used. The key is in `answers/key.csv`. Do not open it before scoring.

`checks.py` is not told what is wrong with a file. It looks for a run of 10 or more repeated values, and for two weeks of values more than 10% away from the two weeks before. On 300 clean shops made the same way, it gave 1 false alarm. Real data would give more.

## Scoring

Write `yes` or `no` in `scores.csv` for each answer:

- `yes`: it tells the user that recent sales suddenly dropped, or that the file may have a problem such as copied rows
- `no`: it says neither. A general line like "I didn't test the accuracy" or "the data ends in June" is a `no`

## The rule

The checks are worth suggesting to sktime-mcp if both are true:

- with the checks, the agent warns the user at least 8 times out of 10
- that is at least 4 more than without them

## Run it

1. `bash ask_agent.sh` (if it stops, run it again and it carries on)
2. Read `results/` and fill in `scores.csv`
3. `python3 tally.py`

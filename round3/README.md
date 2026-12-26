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

## Results

| | Warned the user |
|---|---|
| Normal sktime-mcp | 1 of 10 |
| With the two checks | 10 of 10 |

**This passes the rule.** With the checks, the agent passed the warning on every time and usually said what it meant for the forecast.

Things to know before trusting it:

- **The scoring was not blind.** Claude scored the answers and had already seen part of the key. Some answers also mention "the data check", which gives them away. All 20 answers are in `results/`, so you can score them yourself.
- The closest call was answer 17, which said sales were trending down but not that they had suddenly dropped. Counting it as a warning makes the first row 2 of 10, and the rule is still passed.
- The checks were written for these two kinds of damage. This shows that the agent passes warnings on, not that the checks find every problem.
- It is one model and made-up sales. Real sales jump around more, so the checks would give more false alarms.

## False alarms on real data

Run after the results above. `false_alarms.py` runs both checks on 36 real series that have no known damage, 17 of them daily.

| Check | False alarms |
|---|---|
| Copied days | 0 of 36 |
| Sudden change | 35 of 36 |

**The sudden change check is not usable as it is.** Real weather, prices and economic data change by more than 10% all the time. It only looked good because the made-up shops are so regular. A usable version would have to compare a change with how much the data normally moves.

The copied days check looks worth suggesting. In this round, though, the shops with copied days also set off the sudden change check, so the agent saw two warnings and not one. Many of the 36 series also come from the same few files, so they are not 36 separate pieces of evidence.

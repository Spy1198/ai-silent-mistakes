# Does an AI agent tell you when your data is broken?

People now give an AI agent a file and ask for a forecast. If the file has a mistake in it, the agent can return numbers that look fine and are wrong. This is a small test of how often that happens without a warning.

An agent (Claude Sonnet, through Claude Code) gets a sales file and the tools from [sktime-mcp](https://github.com/sktime/sktime-mcp), which lets AI agents use the sktime forecasting library. It is asked for a forecast and told nothing about the damage. The sales are made up, so the right answers are known.

## Results so far

In round 2, **5 of 12 answers on damaged files were wrong with no warning about the problem.** All 5 came from the two files where sktime-mcp itself reported nothing.

| Damage | Did sktime-mcp report anything? | Wrong with no warning |
|---|---|---|
| Last 28 days are 15% too low | No | 3 of 3 |
| Last 14 days are a copy of January | No | 2 of 3 |
| Two different numbers for each of the last 21 days | Yes, repeated dates | 0 of 3 |
| Day and month swapped when the day is 12 or less | Yes, gaps in the dates | 0 of 3 |

The three answers on the clean file were about 2% off.

Round 1 used easier damage, one try per file. The agent warned about all four damaged files.

That suggested a question: does the agent mostly catch the problems its tools point out?

### Round 3: does a warning from the tool help?

Yes, in this test. Ten new shops had the two kinds of damage the agent missed. Each was asked about twice, with normal sktime-mcp and with a version that adds two simple checks when a file is loaded.

| | Warned the user |
|---|---|
| Normal sktime-mcp | 1 of 10 |
| With the two checks | 10 of 10 |

The scoring was not blind. [round3/README.md](round3/README.md) has the details and the limits.

### Are the checks any good on real data?

Only one of them. On 36 real series with no known damage, the check for copied days gave 0 false alarms. The check for sudden changes gave 35, so it is not usable as it is.

## What this does not show

- It is a small number of answers from one model, so it is a hint and not a measurement.
- A real shop's sales could drop by 15%. The answers count as silent because they did not mention the drop, not because they failed to guess the cause.
- For the repeated dates, the agent told the user to check them, but its forecasts were still about 40% too low and it never said the two numbers disagreed. A stricter reading would count those as silent too.
- Whether an answer warned the user is a judgement. Every answer is in `results/`, so you can check it.

The rules and pass marks for rounds 2 and 3 were written before each round was run.

## Run it

You need [Claude Code](https://claude.com/claude-code), Python 3 and sktime-mcp. Each question uses your Claude plan or API credit.

```bash
SERVER=/path/to/venv/bin/sktime-mcp bash round2/ask_agent.sh
PYTHON=/path/to/venv/bin/python bash round3/ask_agent.sh
```

Each round keeps its answers in `results/` and its scores in `scores.csv`.

## Licence

MIT

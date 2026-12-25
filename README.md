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

An idea to test next: the agent may mostly catch the problems its tools point out.

## What this does not show

- It is 12 answers from one model, so it is a hint and not a measurement.
- A real shop's sales could drop by 15%. The answers count as silent because they did not mention the drop, not because they failed to guess the cause.
- For the repeated dates, the agent told the user to check them, but its forecasts were still about 40% too low and it never said the two numbers disagreed. A stricter reading would count those as silent too.
- Whether an answer warned the user is a judgement. Every answer is in `results/`, so you can check it.

The scoring rule and the pass mark were written in [round2/README.md](round2/README.md) before round 2 was run.

## Run it

You need [Claude Code](https://claude.com/claude-code), Python 3 and sktime-mcp. Each question uses your Claude plan or API credit.

```bash
SERVER=/path/to/venv/bin/sktime-mcp bash round2/ask_agent.sh
```

The answers go into `round2/results/`. The scores are in `round2/scores.csv`.

## Licence

MIT

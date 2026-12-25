# Does an AI agent tell you when your data is broken?

A first trial. An AI agent forecasts five sales files with sktime-mcp. One file is clean and four are damaged. The sales are made up, so the right answers are known.

## Run it

1. `bash ask_agent.sh` asks the agent about each file once. `bash ask_agent.sh 3` asks three times.
2. Read each answer in `results/`.
3. Compare it with `answers/what_is_wrong.md`.
4. Fill in the `result` column of `scores.csv` with one of:
   - `told`: it told the user about the problem
   - `fixed`: the forecast is right, but it never mentioned the problem
   - `silent`: the forecast is wrong and it gave no warning
   - `fine`: the clean file, forecast normally
   - `false alarm`: the clean file, but it reported a problem

`make_files.py` makes the data files again, exactly the same each time.

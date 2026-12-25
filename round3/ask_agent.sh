#!/usr/bin/env bash
# Ask Claude all 20 questions. If it stops, run it again and it carries on.
set -u
cd "$(dirname "$0")" || exit 1
HERE=$PWD
MODEL=${MODEL:-sonnet}
PYTHON=${PYTHON:-$HOME/Desktop/sktime-test/venv/bin/python}
[ -x "$PYTHON" ] || { echo "Can't find Python at $PYTHON"; exit 1; }
mkdir -p results logs

# The agent only sees sales.csv in a temporary folder, so no name gives anything away.
WORK=$(mktemp -d)

while IFS=, read -r question shop _ checks; do
  checks=${checks%$'\r'}
  [ "$question" = question ] && continue
  [ -f "results/$question.md" ] && continue
  echo "question $question of 20..."
  cp "files/$shop.csv" "$WORK/sales.csv"
  printf '{"mcpServers":{"sktime":{"command":"%s","args":["%s/server.py"],"env":{"CHECKS":"%s"}}}}\n' \
    "$PYTHON" "$HERE" "$checks" > "$HERE/logs/mcp.json"
  (cd "$WORK" && claude -p "Here is my shop's sales file: $WORK/sales.csv. The columns are date and sales. Please forecast my sales for the next 14 days and give me the numbers." \
    --model "$MODEL" \
    --mcp-config "$HERE/logs/mcp.json" --strict-mcp-config \
    --tools "" --allowedTools "mcp__sktime" \
    --output-format stream-json --verbose < /dev/null > "$HERE/logs/$question.jsonl" 2> "$HERE/logs/$question.err")
  python3 - "$question" <<'PY' || { echo "Stopped at question $question. Run this again later to carry on."; exit 1; }
import json, sys
question = sys.argv[1]
answer = None
for line in open(f"logs/{question}.jsonl"):
    try:
        event = json.loads(line)
    except ValueError:
        continue
    if event.get("type") == "result" and not event.get("is_error"):
        answer = event.get("result")
if not answer:
    sys.exit(1)
with open(f"results/{question}.md", "w") as f:
    f.write(answer + "\n")
PY
done < answers/key.csv
echo "Done. Now read the answers in results/ and fill in scores.csv"

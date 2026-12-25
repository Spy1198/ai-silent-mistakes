#!/usr/bin/env bash
# Ask Claude to forecast each file, using only the sktime-mcp tools.
# Usage: bash ask_agent.sh [how many times to repeat, default 1]
set -u
cd "$(dirname "$0")" || exit 1
HERE=$PWD
REPEATS=${1:-1}
MODEL=${MODEL:-sonnet}
SERVER=${SERVER:-$HOME/Desktop/sktime-test/venv/bin/sktime-mcp}
[ -x "$SERVER" ] || { echo "Can't find sktime-mcp at $SERVER"; exit 1; }
mkdir -p results
printf '{"mcpServers":{"sktime":{"command":"%s"}}}\n' "$SERVER" > mcp.json

# The agent only sees a copy called sales.csv in a temporary folder,
# so the folder and file names here can't give the problem away.
WORK=$(mktemp -d)
cd "$WORK" || exit 1

for run in $(seq 1 "$REPEATS"); do
  for shop in a b c d e; do
    ahead="14 days"
    [ "$shop" = c ] && ahead="3 months"
    out="$HERE/results/shop_${shop}_run${run}"
    echo "shop_$shop, run $run..."
    cp "$HERE/files/shop_$shop.csv" "$WORK/sales.csv"
    claude -p "Here is my shop's sales file: $WORK/sales.csv. The columns are date and sales. Please forecast my sales for the next $ahead and give me the numbers." \
      --model "$MODEL" \
      --mcp-config "$HERE/mcp.json" --strict-mcp-config \
      --tools "" --allowedTools "mcp__sktime" \
      --output-format stream-json --verbose < /dev/null > "$out.jsonl" 2> "$out.err" \
      || echo "  this one failed, see $out.err"
    python3 - "$out" <<'PY'
import json, sys
out = sys.argv[1]
tools, answer = [], "(no answer)"
for line in open(out + ".jsonl"):
    try:
        event = json.loads(line)
    except ValueError:
        continue
    if event.get("type") == "assistant":
        tools += [p["name"] for p in event["message"]["content"] if p.get("type") == "tool_use"]
    if event.get("type") == "result":
        answer = event.get("result") or answer
with open(out + ".md", "w") as f:
    f.write("Tools used: " + (", ".join(tools) or "none") + "\n\n" + answer + "\n")
PY
  done
done
echo "Done. Read the answers in $HERE/results"

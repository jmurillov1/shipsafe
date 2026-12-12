#!/usr/bin/env bash
# Run `claude plugin eval` the way this repository needs it, and keep the results outside the repository.
#
# Usage: scripts/run-evals.sh NAME [claude plugin eval options]
#   scripts/run-evals.sh activation --tag activation --ablation none --runs 3
#   scripts/run-evals.sh code --tag write --tag fix --runs 3
#
# Environment (all optional):
#   SHIPSAFE_EVAL_MODEL      model for the agent and the judge (default sonnet)
#   SHIPSAFE_EVAL_MAX_COST   cost cap in USD for this run (default 5)
#   SHIPSAFE_EVAL_RESULTS    where results go (default ~/shipsafe-eval-results)
#   SHIPSAFE_EVAL_TMP        temporary folder outside /tmp (default ~/.cache/shipsafe-eval-tmp)
#   SOCAT_DIR                folder holding a socat binary, when it is not installed
#
# Why: the eval sandbox denies writes under /tmp, and every run works under TMPDIR, so the shell could not write
# files. It also refuses to start a shell without socat and bwrap. Every run is a real model call on your account.
set -euo pipefail
here=$(cd "$(dirname "$0")/.." && pwd)
name=${1:?usage: run-evals.sh NAME [claude plugin eval options]}
shift

[ -n "${SOCAT_DIR:-}" ] && export PATH="$SOCAT_DIR:$PATH"
for tool in bwrap socat claude python3; do
  command -v "$tool" > /dev/null || { echo "$tool is not installed. The shell tool of the eval sandbox needs bwrap and socat (apt install bubblewrap socat)." >&2; exit 1; }
done

model=${SHIPSAFE_EVAL_MODEL:-sonnet}
cap=${SHIPSAFE_EVAL_MAX_COST:-5}
out=${SHIPSAFE_EVAL_RESULTS:-$HOME/shipsafe-eval-results}/$(date -u +%Y%m%dT%H%M%SZ)-$name
tmp=${SHIPSAFE_EVAL_TMP:-$HOME/.cache/shipsafe-eval-tmp}
case "$tmp" in /tmp | /tmp/*) echo "SHIPSAFE_EVAL_TMP must be outside /tmp: the eval sandbox denies writes there." >&2; exit 1 ;; esac
mkdir -p "$out" "$tmp"
export TMPDIR=$tmp

python3 - "$out/meta.json" "$model" "$cap" "$name" "$*" "$(claude --version)" "$(git -C "$here" rev-parse --short HEAD 2> /dev/null || echo none)" << 'PY'
import json, sys, datetime
path, model, cap, name, args, version, commit = sys.argv[1:]
json.dump({"name": name, "model": model, "judge_model": model, "max_cost_usd": cap, "args": args, "claude_version": version,
           "commit": commit, "date": datetime.datetime.now(datetime.timezone.utc).isoformat()}, open(path, "w"), indent=2)
PY

cd "$here"
status=0
claude plugin eval . --scaffold --trust-plugin --no-publish --keep-temp --model "$model" --judge-model "$model" \
  --concurrency 2 --max-cost-usd "$cap" --json "$out/result.json" --output-dir "$out/report" \
  --allow-tools "Read(//${here#/}/skills/**)" Bash Write Edit "$@" > "$out/run.log" 2>&1 || status=$?

if [ -f "$out/result.json" ]; then
  python3 "$here/scripts/summarize-evals.py" "$out/result.json" | tee "$out/summary.txt"
  # Keep the traces with the results, then remove the kept sandboxes (they sit under TMPDIR and hold copies of the fixtures).
  mkdir -p "$out/traces"
  python3 - "$out/result.json" "$out/traces" << 'PY'
import json, os, shutil, sys
data = json.load(open(sys.argv[1]))
for case in data["cases"]:
    for arm, runs in case["arms"].items():
        for number, run in enumerate(runs):
            if os.path.isfile(run["tracePath"]):
                shutil.copy(run["tracePath"], os.path.join(sys.argv[2], f"{case['name']}.{arm}.{number}.jsonl"))
PY
else
  echo "No result file. See $out/run.log" >&2
fi
chmod -R u+rwx "$tmp" 2> /dev/null || true
rm -rf "${tmp:?}"/claude-eval-*
echo "Results: $out (exit $status)"
exit "$status"

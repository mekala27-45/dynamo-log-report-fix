#!/usr/bin/env bash
# Builds the task image and checks the three calibration runs from the README:
# the oracle must score 1, a no-op agent 0, and an off-by-one solver 0.
# Mirrors what Harbor mounts: /solution, /tests and /logs.
set -euo pipefail

root="$(cd "$(dirname "$0")/.." && pwd)"
task="$root/log-report"
image="log-report-calibration"

docker build -q -t "$image" "$task/environment" > /dev/null

run() {
  local name="$1" agent="$2" want="$3"
  local logs
  logs="$(mktemp -d)"
  docker run --rm --network none \
    -v "$task/solution:/solution:ro" \
    -v "$task/tests:/tests:ro" \
    -v "$logs:/logs" \
    "$image" bash -c "$agent bash /tests/test.sh > /logs/pytest.txt 2>&1"
  local got
  got="$(cat "$logs/verifier/reward.txt")"
  if [ "$got" != "$want" ]; then
    echo "FAIL $name: reward $got, expected $want"
    cat "$logs/pytest.txt"
    exit 1
  fi
  if [ ! -s "$logs/verifier/ctrf.json" ]; then
    echo "FAIL $name: no ctrf.json written"
    exit 1
  fi
  echo "ok   $name: reward $got"
}

run oracle "bash /solution/solve.sh &&" 1
run nop "" 0
run off-by-one "bash /solution/solve.sh && python3 -c 'import json; p=\"/app/report.json\"; d=json.load(open(p)); d[\"total_requests\"]+=1; json.dump(d, open(p, \"w\"))' &&" 0

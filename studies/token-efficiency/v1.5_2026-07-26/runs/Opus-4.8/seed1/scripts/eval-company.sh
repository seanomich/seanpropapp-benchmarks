#!/bin/bash
# Robust per-company eval. Opus and Codex run as SEPARATE resumable passes so a
# flaky/capped Codex never stalls Opus. Each pass re-runs until complete (the
# harness skips cached cells), surviving intermittent CLI/Dropbox hangs.
# Usage: eval-company.sh <Company> [opus|codex|drift|all]
set -u
CO="$1"; STAGE="${2:-all}"
ROOT="<study-root>/08_Benchmarking/TokenEfficiency_Study_2026-06-19/$CO"
cd <repo>
LOG="/tmp/eval-$CO.log"

run_opus() {
  for i in $(seq 1 15); do
    n=$(ls "$ROOT/verdicts/" 2>/dev/null | grep -c 'opus\.')
    echo "[$CO opus] pass $i: $n/18"
    [ "$n" -ge 18 ] && break
    timeout 1200 npx tsx scripts/study-judge.ts "$CO" opus >> "$LOG" 2>&1 || echo "[$CO opus] pass exited $?"
  done
}
run_codex() {
  [ -f "$ROOT/verdicts/_codex_capped.txt" ] && { echo "[$CO codex] capped marker present; skipping"; return; }
  for i in $(seq 1 15); do
    n=$(ls "$ROOT/verdicts/" 2>/dev/null | grep -c 'codex\.')
    echo "[$CO codex] pass $i: $n/18"
    { [ "$n" -ge 18 ] || [ -f "$ROOT/verdicts/_codex_capped.txt" ]; } && break
    timeout 1200 npx tsx scripts/study-judge.ts "$CO" codex >> "$LOG" 2>&1 || echo "[$CO codex] pass exited $?"
  done
}
run_drift() {
  for i in $(seq 1 6); do
    [ -f "$ROOT/drift/summary.json" ] && break
    timeout 900 npx tsx scripts/study-drift.ts "$CO" >> "$LOG" 2>&1 || echo "[$CO drift] pass exited $?"
  done
}

case "$STAGE" in
  opus) run_opus ;;
  codex) run_codex ;;
  drift) run_drift ;;
  all) run_opus; run_codex; run_drift ;;
esac

o=$(ls "$ROOT/verdicts/" 2>/dev/null | grep -c 'opus\.'); c=$(ls "$ROOT/verdicts/" 2>/dev/null | grep -c 'codex\.')
echo "[$CO] stage=$STAGE DONE: opus=$o/18 codex=$c/18 drift=$([ -f "$ROOT/drift/summary.json" ] && echo yes || echo NO) capped=$([ -f "$ROOT/verdicts/_codex_capped.txt" ] && echo YES || echo no)"

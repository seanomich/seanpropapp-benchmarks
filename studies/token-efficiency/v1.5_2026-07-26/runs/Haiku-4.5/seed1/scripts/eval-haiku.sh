#!/bin/bash
# Haiku token-efficiency QUALITY eval (#533 appendix). Opus judge + intra-run
# drift, pointed at the HAIKU study root via STUDY_ROOT (the repo scripts default
# to the Opus study dir, so STUDY_ROOT MUST be exported -- this is the fix for
# eval-company.sh's hardcoded Opus ROOT). Codex SKIPPED per the Plus weekly cap.
# Resumable (the judge skips cached verdicts), single-instance locked, paced.
# Launch ONCE, detached.
set -u
HROOT="<study-root>/08_Benchmarking/TokenEfficiency_Haiku_seed1_2026-06-22"
cd <repo>
export STUDY_ROOT="$HROOT"
LOG="$HROOT/eval.log"
LOCK="$HROOT/.eval.lock"
if [ -f "$LOCK" ] && kill -0 "$(cat "$LOCK" 2>/dev/null)" 2>/dev/null; then
  echo "[eval] already running (pid $(cat "$LOCK"))"; exit 1; fi
echo $$ > "$LOCK"; trap 'rm -f "$LOCK"' EXIT
mkdir -p /tmp/study-clean
[ -f /tmp/study-clean/empty-mcp.json ] || echo '{"mcpServers":{}}' > /tmp/study-clean/empty-mcp.json
echo "[eval] $(date) start STUDY_ROOT=$HROOT (Opus judge + drift; Codex skipped per Plus cap)" | tee -a "$LOG"
for CO in Tesla Pendo DocuSign Cursor; do
  for i in $(seq 1 12); do
    n=$(ls "$HROOT/$CO/verdicts/" 2>/dev/null | grep -c 'opus\.'); n=${n:-0}
    echo "[$CO opus] pass $i: $n/18 before" | tee -a "$LOG"
    [ "$n" -ge 18 ] && break
    timeout 2400 npx tsx scripts/study-judge.ts "$CO" opus >> "$LOG" 2>&1 || echo "[$CO opus] pass $i exited $?" | tee -a "$LOG"
  done
  for i in $(seq 1 6); do
    [ -f "$HROOT/$CO/drift/summary.json" ] && break
    echo "[$CO drift] pass $i" | tee -a "$LOG"
    timeout 1800 npx tsx scripts/study-drift.ts "$CO" >> "$LOG" 2>&1 || echo "[$CO drift] pass $i exited $?" | tee -a "$LOG"
  done
  fin=$(ls "$HROOT/$CO/verdicts/" 2>/dev/null | grep -c 'opus\.'); fin=${fin:-0}
  echo "[$CO] done: opus $fin/18, drift $([ -f "$HROOT/$CO/drift/summary.json" ] && echo yes || echo NO)" | tee -a "$LOG"
done
echo "[eval] $(date) ALL DONE" | tee -a "$LOG"

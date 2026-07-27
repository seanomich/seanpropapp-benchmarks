#!/bin/bash
# Single-owner, race-proof, resumable generation orchestrator (#533 / #537 lessons).
# Runs companies SEQUENTIALLY (never parallel on the same study) through the
# resumable generator, which skips already-generated cells. Launch ONCE, detached.
#
# Usage: STUDY_MODEL=claude-haiku-4-5 STUDY_ROOT=<dir> bash scripts/study-orchestrator.sh <Co> [Co...]
set -u
: "${STUDY_MODEL:?set STUDY_MODEL}"; : "${STUDY_ROOT:?set STUDY_ROOT}"
cd <repo>
COMPANIES=("$@"); [ ${#COMPANIES[@]} -eq 0 ] && COMPANIES=(Tesla Pendo DocuSign Cursor)
LOCK="$STUDY_ROOT/.orchestrator.lock"
LOG="$STUDY_ROOT/orchestrator.log"

# Single-instance guard: refuse a second orchestrator on this study.
if [ -f "$LOCK" ] && kill -0 "$(cat "$LOCK" 2>/dev/null)" 2>/dev/null; then
  echo "[orchestrator] another instance is live (pid $(cat "$LOCK")); abort." | tee -a "$LOG"; exit 1
fi
echo $$ > "$LOCK"
trap 'rm -f "$LOCK"' EXIT

echo "[orchestrator] $(date) start model=$STUDY_MODEL root=$STUDY_ROOT companies=${COMPANIES[*]}" | tee -a "$LOG"
for CO in "${COMPANIES[@]}"; do
  echo "[orchestrator] $(date) === $CO: generating (resumable) ===" | tee -a "$LOG"
  # Up to 6 passes per company: the generator is resumable, so a transient CLI/
  # quota failure that throws just gets re-entered and fills the remaining gaps.
  for pass in $(seq 1 6); do
    n=$(wc -l < "$STUDY_ROOT/$CO/measurements.jsonl" 2>/dev/null | tr -d ' '); n=${n:-0}
    echo "[orchestrator] $CO pass $pass: $n/72 cells before" | tee -a "$LOG"
    [ "$n" -ge 72 ] && { echo "[orchestrator] $CO complete (72/72)" | tee -a "$LOG"; break; }
    STUDY_MODEL="$STUDY_MODEL" STUDY_ROOT="$STUDY_ROOT" timeout 5400 npx tsx scripts/study-gen.ts "$CO" >> "$LOG" 2>&1 \
      || echo "[orchestrator] $CO pass $pass exited $?" | tee -a "$LOG"
  done
  fin=$(wc -l < "$STUDY_ROOT/$CO/measurements.jsonl" 2>/dev/null | tr -d ' '); fin=${fin:-0}
  echo "[orchestrator] $(date) $CO done: $fin/72" | tee -a "$LOG"
done
echo "[orchestrator] $(date) ALL DONE" | tee -a "$LOG"

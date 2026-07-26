# v1.5 analysis: the 95% re-derivation

This directory holds the **analysis**, not a data slice. It exists because the study's
published interpretation changed, and the arithmetic behind that change should be
inspectable. See [`../CORRECTIONS.md`](../CORRECTIONS.md) for what changed and why.

## What is here

| File | What it is |
|---|---|
| `stats.py` | The recompute. Every figure in the correction comes from this script. |
| `stats_output.txt` | Its complete output, as run on 2026-07-26. |

## What you can and cannot verify from this directory

**You can** read the exact method: how effects are pooled (per company, n = 4, so
df = 3 and t\* = 3.18245), how equivalence is tested (TOST at alpha = 0.05 against 0.25
and 0.50 point margins), and how every published number was produced. `stats_output.txt`
is the full result set, not a summary, so any figure quoted in the study can be found in
it.

**You cannot** re-run it end to end from this repo alone. The raw inputs it reads (per
module judge verdicts, `measurements.jsonl`, drift audits, across four models x four
companies x three seeds x four arms) are not published in this slice. Point
`TOKENEFF_RUNS` at a copy of those run directories to execute it:

```sh
TOKENEFF_RUNS=/path/to/runs python3 stats.py
```

Stating that plainly rather than implying full reproducibility: the script is the method
record and `stats_output.txt` is the verifiable artifact. Publishing the complete raw
corpus is a separate step.

## The unit of analysis, since it is the easiest thing to get wrong

Effects are pooled **per company**, not per model and not per module. For each company,
the per-model deltas are averaged, and the confidence interval is taken across the four
company values. That is why the degrees of freedom are 3 and the intervals are wide: this
study has four independent units, and the intervals honestly reflect that.

An earlier attempt to check one figure by pooling across *models* instead produced
[-0.24, -0.10] where the correct per-company pooling gives [-0.31, -0.03]. Same sign, same
verdict, different interval. If you are checking a number and it disagrees at the second
decimal, check the pooling unit first.

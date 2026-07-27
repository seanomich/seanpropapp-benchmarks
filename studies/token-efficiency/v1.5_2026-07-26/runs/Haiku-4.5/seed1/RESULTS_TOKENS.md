# Haiku token-efficiency: TOKEN result (from logged measurements, no model runs)

Date: 2026-06-27. Source: the 206 per-cell rows already logged in
`<company>/measurements.jsonl` during the 2026-06-22 generation (paused at
206/288). Computed by `aggregate-tokens.py` (pure data, zero LLM tokens).

## Why this finishes the token analysis without spending tokens
The token-saving result is a property of the **assembled prompt** each arm
sends, which `study-gen.ts` logged per cell (`prompt_est_tokens` = methodology
input the BYOK path sends; `ctx_est_tokens` = the prior-output cascade that
compression targets; `output_tokens`). It does NOT depend on the Opus judge.
The judge/drift eval only answers the separate QUALITY/coherence question.
So the token dimension is complete from logs alone.

## Result (matched-module vs control, pooled across 4 companies)

| Arm | n cells | input cut | context (cascade) cut | total cut | input cut (mean-of-co ± sd) |
|---|--:|--:|--:|--:|--:|
| T2 (foundation full, rest digest) | 72/72 | -25.5% | -37.3% | -19.4% | -25.4% ± 5.0% |
| T3 (deps full, rest digest) | 60/72 | -38.9% | -61.2% | -26.6% | -37.3% ± 6.3% |
| T1 (all digest) | 2/72 | insufficient | | | excluded |

Per-company detail and the script are in this folder (`aggregate-tokens.py`).

## Finding
- **The token saving generalizes to Haiku.** T3 cuts ~39% of input (~61% of the
  prior-output cascade) and ~27% of total tokens, sitting right on the
  established Opus+Sonnet 3-seed headline (input -36..-41%, total -28..-30%).
  Compression is a model-robust efficiency lever, as expected: it operates on
  context text volume, not on the model.
- T3 remains the sweet spot (bigger cut than T2; T1's extra aggression is not
  worth it and is unmeasured here anyway).

## Coverage / honesty
- control 72/72 and T2 72/72 complete. T3 60/72: the matched ratio is computed
  per company over modules present in both arms, so it is unbiased w.r.t. the 12
  missing cells unless those modules are systematically extreme; the mean-of-
  company sd (±6.3%) is consistent, so the ratio is robust for an appendix.
- T1 (all-digest) has only 2 cells logged: excluded. T1 is not the adopted
  design, so this does not affect the recommendation.

## What is NOT covered here (and would cost tokens)
- Haiku QUALITY / intra-run coherence under compression (the appendix's
  "does an inferior model drift more?" question). That needs the Opus judge
  (~288 calls) + drift auditor and is a SEPARATE question from the token
  analysis. Left for an explicit decision; not required for the token result
  or for the core publishable finding (which is already done on Opus+Sonnet).
- Absolute $ cost: derivable from prompt_est + output x Haiku list price; the
  logged `cli_total_cost_usd` is overhead-inclusive (CLI MCP/CLAUDE.md context)
  per the #537 lesson, so use it only as a labelled reference, not the headline.

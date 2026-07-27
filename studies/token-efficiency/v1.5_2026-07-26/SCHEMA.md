# Slice layout and file schema

Everything a reader or a model needs to navigate this corpus without reverse-engineering
it. Field-level provenance lives in [`manifest.json`](manifest.json); this file explains
the shapes.

## Directory layout

```
runs/<Model>/seed<N>/<Company>/
    <arm>/<MODULE_ID>.md        the generated module output
    verdicts/<judge>.<MODULE_ID>.txt
    measurements.jsonl          one row per module run
    drift/                      internal-cohesion audit
```

`<Model>` is `Haiku-4.5`, `Sonnet-4.6`, `Sonnet-5`, `Opus-4.8`.
`<arm>` is `control`, `T2`, `T3`, `T1`. See `manifest.json` for the current labels;
`T2` and `T1` were renamed after an earlier publication and both names are recorded there.

A complete company holds **126** `.md` files: 18 modules x 4 arms, plus the digests the
compressed arms generate.

## `measurements.jsonl`

One JSON object per line, one line per module run.

| Field | Meaning |
|---|---|
| `arm` | `control`, `T2`, `T3` or `T1` |
| `company`, `module` | which cell |
| `seq` | **position in the 18-module chain**, 1-indexed. This is the authoritative run order |
| `prompt_est_tokens` | assembled prompt size, the published cost basis |
| `output_tokens` | tokens generated |
| `ctx_est_tokens` | carried context portion of the prompt, the part compression targets |
| `words` | output word count |
| `cli_input`, `cli_cache_read`, `cli_cache_creation`, `cli_total_cost_usd` | harness-reported figures. **Not** the published cost basis, since they reflect CLI caching a BYOK user does not get |

72 rows is a complete company: 18 modules x 4 arms.

## `verdicts/<judge>.<MODULE_ID>.txt`

Blind scoring. The first line is the anonymised arm order for that comparison:

```
ORDER=T1,control,T2,T3

A1_QUALITY: 8
A1_INSIGHT: 8
A1_CONSISTENCY: 7
A2_QUALITY: 8
...
```

`A1` maps to the first arm in `ORDER`, `A2` to the second, and so on. **The judge never
saw the arm labels**, which is what makes the comparison blind, and it is why the mapping
must be read from `ORDER` rather than assumed to be positional in the directory sense.

`CONSISTENCY` here is the judge's per-output score. It is **not** the study's Internal
Cohesion metric, which comes from the separate drift audit below. The two moved in
opposite directions under compression, so conflating them produces contradictory
conclusions. Do not treat them as the same measure.

`codex.*` files additionally carry the Codex CLI's own session header, which **records the
judge model served** (`model: gpt-5.5`, `provider: openai`, `reasoning effort: medium`).
That is the provenance record for the cross-judge: the harness invokes a bare `codex exec`
and does not pin a version, so the CLI's header is the authority for what actually scored
each cell. Local filesystem paths in those headers were replaced with placeholders before
publication; nothing else in the files was altered.

18 verdict files per judge is a complete company.

## `drift/`

The internal-cohesion audit: each later module checked against the run's **own** earlier
modules, producing `coherence_score` (0 to 10) plus logged contradiction incidents. This
is the study's Internal Cohesion metric. It compares a run to itself, never to an external
reference run.

## Reproducing the published numbers

[`../v1.5_analysis/stats.py`](../v1.5_analysis/stats.py) consumes exactly this corpus:

```sh
TOKENEFF_RUNS=<path to a copy of runs/> python3 ../v1.5_analysis/stats.py
```

Note the analysis pools **per company** (n = 4, so df = 3), not per model and not per
module. Getting that wrong is the most common way to fail to reproduce an interval.

## What is deliberately absent

Harness logs, heartbeat files, aborted runs, and the incomplete Claude Fable 5 arm. The
inclusion rule is in `manifest.json`: this slice holds exactly the runs the published
analysis consumed, and nothing that was discarded as a defect.

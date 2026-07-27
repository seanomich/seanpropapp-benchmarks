# Token-Efficiency Study — Pre-Registration (2026-06-19)

Issue #533. Pre-registered before judging to keep the analysis honest. Frames the
context-strategy vs insight-quality tradeoff for publication on /benchmark
(separate table, lower on the page; never merged into Table 1).

## Hypothesis
Compressing the prior-output context fed to each module reduces input tokens
(the ~92% cost driver) without degrading the compounding quality/consistency of a
full analysis — and "foundation full, periphery digested" (T2) is at least as good
as the full re-feed.

## Design — CLOSED-LOOP full chain (the key property)
For each company × arm, the **entire 18-module analysis is generated in execution
order**, and each module is fed the prior outputs THIS ARM produced, shaped by the
arm's strategy. Quality and cost therefore **compound** down the chain. (The earlier
prototype digested the *baseline* outputs, so it could not see compounding — this fixes that.)

Execution order: SETUP, TAM_SIZING, ICP, JTBD, COMPETITIVE, POSITIONING, PITCHES,
QUOTES, PRESS_RELEASE, DISCOVERY, GAP, VALUE_STACK, MOAT, UNIT_ECON, GTM,
TOP_QUESTIONS, IDEAS, EXEC_SUMMARY.

## Arms (what a completed prior contributes to a later module)
- **control** — full text of every prior (today's behavior)
- **T2** — foundation modules (SETUP, TAM, ICP, JTBD, COMPETITIVE, POSITIONING) full; everything else a ~220-word decisions-preserving digest
- **T3** — only each module's declared `requiredBefore` deps full; rest digest
- **T1** — every prior digested

## Fixed factors
- Companies: Tesla, Pendo, DocuSign, Cursor (run sequentially, one at a time).
- Model: Opus 4.8 (the published value tier). Tier generalization = later phase.
- Persona: investor. Seeds: 1 per cell (n=4 companies is the replication; more seeds = later phase).

## Measurement (clean methodology basis)
- **Methodology input** = the assembled prompt WE build (`prompt_est_tokens`) = what
  the app's BYOK path sends. NOT the CLI's `input_tokens` (those bake in ~18-20K of
  CLI agent/MCP/CLAUDE.md overhead; recorded as `cli_*` reference only).
- **Output** = real `output_tokens` from `claude --print --output-format json`.
- Generation runs from a clean cwd with `--strict-mcp-config` + empty MCP +
  `--setting-sources project,local` to strip CLI overhead from the run cost.
- Cost (clean) computed downstream: input x inPrice + output x outPrice at Opus list
  prices, with a cache-modeled variant.

## Judging
- Blind, 4-way per module: anonymized arms in varied order, scored on QUALITY,
  INSIGHT (the density bar), CONSISTENCY (vs the canonical company baseline).
- **Cross-provider dual-judge:** Opus 4.8 judges every cell (Claude Max, no cap);
  gpt-5.5 (Codex) cross-judges until its weekly cap, then degrades to Opus-only and
  flags those cells; **resumable — Codex fills remaining cells each reset until 100%
  cross-provider coverage** (required before publishing).

## Pre-registered metrics + analysis
- Per arm: total chain methodology input tokens + cost; quality/insight/consistency
  by module **in sequence**.
- **Compounding / causality:** quality delta (arm - control) plotted by module
  position — does an early degradation propagate to later modules? Does T2 hold
  parity end-to-end while cutting tokens?

## Publish threshold (pre-registered)
Publish the tradeoff table only when: (a) all 4 companies complete, (b) cross-provider
dual-judge coverage is 100% (Codex caught up), (c) the headline claim is stable across
companies and both judges. Until then: internal research only. Page framing: factual
research, "implementation in progress" (owner decision), absolute $ pending the #527/#532
clean-cost basis.

## Limitations (to state on publish)
Single seed; one model tier (Opus 4.8); input via `len/4` estimate (count_tokens
refinement pending an API key); CLI-path generation (BYOK API is the production gold
standard). Directional axes firmed by n=4 companies + cross-provider judging.

## Added dimension (2026-06-19, owner): FACT DRIFT / internal coherence

Hypothesis: a core strength of SeanPropApp is **cross-module internal consistency** —
later modules faithfully carry the foundation's facts, producing a coherent business
plan and avoiding the hallucination/drift that siloed or lossy module runs produce.
Compressing context should erode this; full re-feed (control) should preserve it.

A dedicated auditor (`study-drift.ts`) traces canonical **anchors** from each arm's
foundation into its downstream modules and enumerates every misquote/contradiction,
typed:
- **market_sizing** — TAM/SAM/SOM (or financial) figures misquoted downstream.
- **competitive** — competitor set named/omitted/mischaracterized inconsistently.
- **differentiation** — positioning / points-of-differentiation contradicted.
- **other** — any downstream claim contradicting an earlier established fact/decision.

This audits **intra-arm coherence** (does an analysis contradict itself across its own
modules) — the right meaning of "internal consistency" for a business plan. Primary
read: **drift incidents per arm** (total, by type, by severity, by module position).
Prediction under the hypothesis: control (full context) has the fewest incidents;
drift rises as context is compressed (T2 < T3 < T1, roughly), and concentrates in
late synthesis modules. Auditor = Opus 4.8; Codex cross-check added when the cap
allows. Note: our arms vary context *compression*, not *absence*; a fully-siloed
(no-context) arm would be the extreme and is a candidate for a later phase.

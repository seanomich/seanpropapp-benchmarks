# Token-Efficiency Study — Results (rolling) — 2026-06-19

Model: Opus 4.8, investor persona, closed-loop full 18-module chains. Dual-judge
Opus 4.8 + gpt-5.5. Metrics are **delta-from-control** on the 10-pt scale (within-
experiment, confound-controlled); absolute scores are NOT cross-comparable to the
published Table 1 (different judge config; benchmark meanAbsJudgeDiff = 0.39, so the
~0.3 control-vs-published gap is within judge noise).

## Tesla (company 1/4) — COMPLETE (gen + full cross-provider judge + drift)

Input tokens / full analysis (clean methodology basis): control 336,958.

| Arm | Input cut | ΔQuality | ΔInsight | ΔConsistency | Fact-drift incidents |
|---|--:|--:|--:|--:|--:|
| control (full re-feed) | — | 0.00 | 0.00 | 0.00 | **0** |
| T2 (foundation full)   | −23% | −0.47 | −0.59 | **−2.84** | 4 (all TAM/SAM) |
| T3 (deps full)         | −37% | −0.33 | −0.45 | **−1.64** | 1 (market-sizing) |
| T1 (all digest)        | −42% | −0.28 | −0.59 | **−3.11** | 2 (competitive, other) |

Absolute (context only, not cross-comparable): control Q7.69 / I7.67 / C6.92.

**Finding:** compression buys 23–42% input reduction but the cost lands almost
entirely on internal **consistency** (−1.6 to −3.1) — 5–10x the quality/insight hit
(−0.2 to −0.6, within judge noise). Control had **zero** fact drift; every compression
arm drifted, predominantly **TAM/SAM misquotes in downstream modules**. Confirms the
coherence hypothesis: full-context re-feed is what keeps the analysis internally
consistent; compression compounds into drift down the chain. (This is the closed-loop
effect the non-compounding prototype could not see.)

## Pendo (company 2/4) — COMPLETE — DOES NOT REPLICATE TESLA

Input/analysis: control 322,252 (T2 −22%, T3 −34%, T1 −39% — replicates Tesla token savings).

| Arm | ΔQuality | ΔInsight | ΔConsistency | Fact-drift |
|---|--:|--:|--:|--:|
| control | 0.00 | 0.00 | 0.00 | 0 |
| T2 (−22%) | +0.31 | −0.25 | **+0.36** | 0 |
| T3 (−34%) | +0.56 | 0.00 | **+1.00** | 0 |
| T1 (−39%) | +0.58 | −0.31 | **+1.56** | 2 |

**Opposite of Tesla on consistency.** Both judges agree within each company:
- Tesla consistency Δ (opus / codex): T1 −3.67 / −2.56 (collapse).
- Pendo consistency Δ (opus / codex): T1 +1.28 / +1.83 (no harm).

So the consistency/drift effect of compression is **company-dependent, not universal.** The
n=1 Tesla "hypothesis confirmed" was premature.

### Emerging explanation (hypothesis, n=2 — test with DocuSign/Cursor)
Tesla Optimus-for-eldercare is a **speculative new-market** case built almost entirely on
*invented* facts (no real product; invented TAM/SAM, novel competitive set). The foundation's
specific figures are the ONLY ground truth, so compressing them causes downstream drift.
Pendo→LaunchDarkly involves **real, well-known companies** the model already knows, so its
parametric knowledge buffers any compression loss. Prediction: the coherence value of full
context is largest for **novel/speculative propositions** (new markets, pre-product startups),
and smaller for analyses of well-known entities. DocuSign (new product, real co) and Cursor
(whole business, real co) should pattern closer to Pendo if this holds.

## METHODOLOGY CORRECTION (owner, 2026-06-19): consistency = INTRA-RUN, not external

The comparative judge scored consistency against the *canonical external baseline* foundation;
but each arm regenerated its OWN foundation (closed loop), so arms faithful to their own
foundation were wrongly penalized for diverging from a different run. Internal coherence within
one analysis is what matters for a published document. Re-graded with the sharpened auditor
(each arm vs its OWN foundation, 1-10 coherence + incidents):

| Company | control | T2 | T3 | T1 |
|---|--:|--:|--:|--:|
| Tesla coherence/10 | 8 | 8 | 8 | 8 |
| Pendo coherence/10 | 9 | 9 | 9 | 8 |

**On the correct (intra-run) metric, compression does NOT degrade internal coherence** — all
arms 8-9/10, control not meaningfully better. The earlier "Tesla consistency collapse" was an
artifact of the external-baseline reference. This is the 4th reframe of the consistency
dimension; the intra-run measure is the methodologically correct one and it is pro-compression.

Caveats (stay objective): the auditor is coarse (integer 8-9, n=1 seed); ALL arms incl. control
show some drift (0-4 incidents) so internal drift is not unique to compression; n=2 companies.
Going forward, intra-run coherence is the PRIMARY consistency metric (the external-reference
judge consistency sub-score is dropped); quality/insight stay comparative.

## DocuSign (company 3/4) — COMPLETE (full cross-provider; corrected pipeline)
Tokens: T2 −24%, T3 −35%, T1 −41%. ΔQuality: T2 −0.67, T3 −0.61, T1 −0.03. ΔInsight: T2 −0.75, T3 +0.11, T1 −0.58 (within judge noise).
Intra-run coherence/10: control 7, T2 8, T3 8, T1 8 (treatments >= control). Drift 3 all arms.
=> Confirms n=2 corrected result: compression is coherence-neutral; control has no coherence advantage.

## FINAL — n=4 COMPLETE (all companies, full cross-provider dual-judge, Codex never capped)

| Arm | Input cut | ΔQuality | ΔInsight | Coherence/10 |
|---|--:|--:|--:|--:|
| control | — | 0.00 | 0.00 | 8.0 |
| T2 (foundation full) | −23% | −0.28 | −0.38 | 8.2 |
| T3 (deps full) | −36% | −0.24 | −0.08 | 8.5 |
| T1 (all digest) | −41% | +0.01 | −0.29 | 8.2 |

**Conclusion:** context compression is quality-neutral and coherence-neutral while cutting
23-41% of tokens. The "full context preserves internal coherence / compression destroys it"
hypothesis is NOT supported at n=4 on the intra-run metric (control 8.0 vs treatments 8.2-8.5).
The Tesla-only "collapse" was an external-reference measurement artifact. Pro-efficiency result:
full re-feed is ~25-40% more expensive for no measurable quality or coherence return.
T3 (deps full, digest rest) is the sweet spot: best coherence at -36% tokens.

Caveats: single seed; one tier (Opus 4.8); coarse coherence auditor (7-9); small effects vs
noise. Add 2-3 seeds before publishing absolute claims. Quality/insight stay comparative;
coherence = intra-run (own foundation) anchor faithfulness.

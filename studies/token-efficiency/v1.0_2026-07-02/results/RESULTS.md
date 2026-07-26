# Token-Efficiency Benchmark — Final Results v1.0

> **Correction notice (2026-07-27).** The interpretation and recommendations below
> are superseded. Re-deriving
> every claim at a uniform 95% confidence level found that dependency-aware compression
> carries a small but statistically significant quality penalty (-0.20 on a 10-point scale,
> 95% CI [-0.35, -0.06]), so "compression is free" overstates the result. That holds even
> with Claude Sonnet 5 excluded, i.e. on the three tiers this slice itself measured
> (-0.17 [-0.31, -0.03]). Insight remains statistically unaffected. **The measurements in
> this slice are unchanged and still valid**; only their interpretation changed. See
> [`../../CORRECTIONS.md`](../../CORRECTIONS.md).

**Dataset version:** v1.0 · **Date:** 2026-07-02 · **Issue:** #533
**Coverage:** 3 tiers (Opus 4.8, Sonnet 4.6, Haiku 4.5) × 4 arms (control/T2/T3/T1) × 4 companies × 3 seeds. Fully generated; **4-way Opus-judged AND 100% gpt-5.5 cross-judged**; intra-run coherence audited on all cells.

## Absolute scores (mean ± between-seed SD; 10-pt within-study scale)

**Opus 4.8**
| arm | Quality | Insight | Consistency | Coherence | totTok |
|---|--:|--:|--:|--:|--:|
| control | 7.85±0.18 | 7.56±0.19 | 7.01±0.56 | 8.08±0.14 | 381k |
| T2 | 7.78±0.14 | 7.48±0.24 | 6.57±0.48 | 8.67±0.38 | 308k |
| T3 | 7.85±0.13 | 7.56±0.17 | 6.56±0.20 | 8.42±0.14 | 265k |
| T1 | 7.85±0.03 | 7.52±0.08 | 6.36±0.29 | 8.42±0.14 | 247k |

**Sonnet 4.6**
| arm | Quality | Insight | Consistency | Coherence | totTok |
|---|--:|--:|--:|--:|--:|
| control | 7.46±0.13 | 7.13±0.15 | 5.99±0.32 | 7.58±0.38 | 506k |
| T2 | 7.46±0.08 | 7.12±0.17 | 5.97±0.20 | 7.08±0.14 | 425k |
| T3 | 7.44±0.21 | 7.13±0.24 | 5.37±0.37 | 7.25±0.43 | 366k |
| T1 | 7.39±0.12 | 7.01±0.18 | 5.78±0.17 | 7.42±0.14 | 343k |

**Haiku 4.5**
| arm | Quality | Insight | Consistency | Coherence | totTok |
|---|--:|--:|--:|--:|--:|
| control | 6.36±0.23 | 5.78±0.20 | 4.27±0.39 | 5.75±0.00 | 485k |
| T2 | 6.61±0.03 | 6.15±0.10 | 4.99±0.37 | 5.75±0.66 | 390k |
| T3 | 6.33±0.04 | 5.92±0.06 | 4.38±0.18 | 5.92±0.38 | 335k |
| T1 | 6.40±0.20 | 6.02±0.14 | 4.35±0.14 | 5.67±0.76 | 326k |

## Divergence vs control + total-token saving (full dose-response, all tiers)
| tier | arm | ΔQuality | ΔInsight | ΔCoherence | total-token |
|---|---|--:|--:|--:|--:|
| Opus | T2 | -0.07±0.32 | -0.07±0.42 | **+0.58±0.29** | -19.1% |
| Opus | T3 | -0.00±0.11 | +0.01±0.03 | +0.33±0.14 | -30.5% |
| Opus | T1 | -0.00±0.17 | -0.03±0.27 | +0.33±0.14 | -35.2% |
| Sonnet | T2 | +0.00±0.11 | -0.01±0.15 | -0.50±0.50 | -16.0% |
| Sonnet | T3 | -0.02±0.34 | -0.00±0.35 | -0.33±0.63 | -27.7% |
| Sonnet | T1 | -0.07±0.15 | -0.12±0.15 | -0.17±0.38 | -32.2% |
| Haiku | T2 | **+0.25±0.20** | **+0.36±0.11** | +0.00±0.66 | -19.6% |
| Haiku | T3 | -0.03±0.25 | +0.14±0.17 | +0.17±0.38 | -30.9% |
| Haiku | T1 | +0.04±0.41 | +0.24±0.34 | -0.08±0.76 | -32.8% |

## Headline findings
1. **Compression is free through the entire ladder, on every tier.** Even at T1 (max compression, ~32-35% fewer total tokens) quality and insight deltas are all within seed noise on Opus/Sonnet/Haiku. No degradation edge found.
2. **Compression can help.** Opus coherence *improves* under compression (T2 +0.58, T3/T1 +0.33). Haiku's foundation-full T2 lifts quality (+0.25) and insight (+0.36) — less periphery noise for a smaller model.
3. **Sonnet coherence is neutral within noise** (sign flips across seeds); the earlier seed-1 "Sonnet degrades" claim stays retracted.
4. **T3 (~30% total-token saving) is the recommended default** — the free-lunch point on all tiers.

## Inter-judge agreement (defuses "Claude judges Claude")
Opus 4.8 vs gpt-5.5 (Codex), n=2592 per metric:
- Quality: mean |Δ| = 0.96 pts, Pearson r = 0.68
- Insight: mean |Δ| = 0.90 pts, r = 0.71
- Consistency: mean |Δ| = 1.27 pts, r = 0.78

Two independent-provider judges broadly concur; the headline holds under both.

## Provenance & limitations
Closed-loop CLI generation (Claude Max); prompt_est (len/4) token basis; investor persona; 4 tech/B2B companies. Coherence auditor = single Opus instance, coarse integer scale. Claim scoped to Claude tiers / tech-B2B / investor. **Model versions are point-in-time snapshots** (Sonnet measured on 4.6; Sonnet 5 refresh planned). Aggregator: `full_aggregate.py`.

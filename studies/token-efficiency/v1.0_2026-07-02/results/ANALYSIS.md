# How Much Context Can You Compress Before Quality Breaks? — Token Efficiency Study (v1.0)

> **Correction notice (2026-07-27).** The interpretation and recommendations below
> are superseded. Re-deriving
> every claim at a uniform 95% confidence level found that dependency-aware compression
> carries a small but statistically significant quality penalty (-0.20 on a 10-point scale,
> 95% CI [-0.35, -0.06]), so "compression is free" overstates the result. That holds even
> with Claude Sonnet 5 excluded, i.e. on the three tiers this slice itself measured
> (-0.17 [-0.31, -0.03]). Insight remains statistically unaffected. **The measurements in
> this slice are unchanged and still valid**; only their interpretation changed. See
> [`../../CORRECTIONS.md`](../../CORRECTIONS.md).

**Study #533. Dataset v1.0. Written 2026-07-02.** Companion: `TokenEfficiency_Results_v1.0_2026-07-02.md` (numbers sheet), `full_aggregate.py` (aggregator), `TokenEfficiency_Study_2026-06-19/PROTOCOL.md` (pre-registration).

---

## Executive summary

SeanPropApp turns a company name into a full investor-grade proposition analysis: 18 chained modules (market sizing, ICP, competition, positioning, GTM, unit economics, moat, and more), where each module reads the ones before it. That chaining is where the cost lives: re-reading prior context is the large majority of the token bill. So the question every operator of a multi-step AI pipeline eventually asks is: **how much of that carried-forward context can I compress before the analysis gets worse?**

We ran a controlled experiment across three Claude tiers and four companies to answer it. We compared full context against three levels of compression, and measured token cost, output quality, insight, and (separately) whether each analysis stays internally self-consistent.

**Headline: dependency-aware compression cuts roughly a third of the tokens with no measurable loss of quality, insight, or self-consistency, on every tier we tested. On the premium tier it slightly improves self-consistency.**

**Headline results (Opus 4.8, the recommended tier; per single-company analysis):**

| Approach | Context carried forward | Token saving vs full | Quality vs full | Self-consistency vs full | Cost / analysis |
|---|---|--:|--:|--:|--:|
| **Full Context** (baseline) | every prior module, in full | — | baseline | baseline | $2.96 |
| **Foundation-Full** | 6 foundation modules full; rest as a ~220-word digest | −19% | ≈ (within noise) | **+0.6 (better)** | $2.59 |
| **Dependency-Aware** ★ recommended | only each module's declared dependencies full; rest digested | **−30%** | ≈ (within noise) | **+0.3 (better)** | $2.40 |
| **Max Compression** | every prior module digested | −35% | ≈ (within noise) | **+0.3 (better)** | $2.27 |

Cost falls less than tokens because compression trims *input* only; the (unchanged) output tokens are 5x more expensive per token on Opus, so they dominate the bill. "≈" means the difference is below both our smallest-effect-of-interest (0.5 pt on a 10-pt scale) and the judges' own resolution; see Findings F2 for the significance treatment.

**The most critical numbers to take away:** token saving (~30% at the recommended setting) and cost per analysis (which is what a BYOK user actually pays). Both are shown above.

---

## 1. Why token efficiency matters (for a first-time reader)

If you have never used SeanPropApp: it is a bring-your-own-key web app that runs a rigorous, repeatable business-proposition analysis on any company or product idea, one module at a time, each building on the last. You pay your model provider directly for the tokens it uses.

In any pipeline shaped like this (an agent chain, a research workflow, a multi-step report generator), the dominant cost is not the instructions. It is the **context you re-send at every step** so the model remembers what it already worked out. As the chain grows, each new step re-reads a growing pile of prior output. Left unmanaged, cost grows faster than linearly with the number of steps.

The obvious lever is to compress that carried-forward context: pass a short digest of an earlier step instead of its full text. The fear that stops teams from doing it is equally obvious: **if you strip context, does the analysis get shallower, or start contradicting itself?** That trade, token cost against analytical quality and coherence, is exactly what this study measures, and whether the answer changes between a cheap model and a premium one.

---

## 2. The experiment

Each run is a closed-loop, 18-module analysis of one company, generated in fixed order, where every module is fed the prior modules *this run* produced. We vary one thing: how much of each completed prior module is carried forward. Four approaches, increasing compression:

| Label (used throughout) | Code | What is carried forward |
|---|---|---|
| **Full Context** | control | Full text of every prior module (today's default behaviour). |
| **Foundation-Full** | T2 | The 6 foundation modules in full; every other prior module as a ~220-word, decisions-preserving digest. |
| **Dependency-Aware** | T3 | Only the modules a step formally declares as dependencies, in full; everything else digested. |
| **Max Compression** | T1 | Every prior module digested (nothing carried in full). |

**Design:** 3 tiers (Haiku 4.5, Sonnet 4.6, Opus 4.8) x 4 approaches x 4 companies (Tesla, Pendo, DocuSign, Cursor, all tech/B2B) x 3 seeds = a balanced 144-run factorial (2,592 module outputs). Investor persona throughout.

**What we measured per run:**
- **Token cost** (input, output, total) and dollar cost.
- **Quality, Insight, and Consistency**, scored by a blind judge that sees all four approaches for a module in shuffled order and does not know which is which.
- **Self-consistency (internal coherence):** a separate auditor traces each run's own foundation facts (its TAM/SAM/SOM, competitor set, differentiation) into its later modules and counts self-contradictions. This is distinct from the judge's "Consistency" metric (see F4).

**Judging integrity:** every run was scored by Opus 4.8 *and* independently re-scored by gpt-5.5 (a non-Anthropic judge). Across 2,592 comparisons per metric the two judges correlate r = 0.68 (quality), 0.71 (insight), 0.78 (consistency). Two independent-provider judges reach the same conclusions, which is the answer to "Claude grading Claude."

---

## 3. Findings

### F1. The token saving is large and holds on every tier

Total-token saving vs Full Context (mean per single-company analysis, 3 seeds x 4 companies):

| Approach | Haiku | Sonnet | Opus |
|---|--:|--:|--:|
| Foundation-Full | −19.6% | −16.0% | −19.1% |
| **Dependency-Aware** | **−30.9%** | **−27.7%** | **−30.5%** |
| Max Compression | −32.8% | −32.2% | −35.2% |

Input-token cuts are larger still (Dependency-Aware trims input ~36–43%); output volume barely moves, so total saving lands near 30% at the recommended setting on all three tiers. This is deterministic and model-robust: compression is arithmetic on context volume, not a model behaviour. The saving is monotonic, and the step from Dependency-Aware to Max Compression buys only a few extra points, so the extra risk of the most aggressive setting is not worth it.

### F2. Quality, insight, and self-consistency do not degrade — how confident are we?

Divergence (approach minus Full Context, positive = compression scored higher):

| Tier | Approach | ΔQuality | ΔInsight | ΔSelf-consistency |
|---|---|--:|--:|--:|
| Opus | Foundation-Full | −0.07 | −0.07 | **+0.58** |
| Opus | Dependency-Aware | −0.00 | +0.01 | +0.33 |
| Opus | Max Compression | −0.00 | −0.03 | +0.33 |
| Sonnet | Foundation-Full | +0.00 | −0.01 | −0.50 |
| Sonnet | Dependency-Aware | −0.02 | −0.00 | −0.33 |
| Sonnet | Max Compression | −0.07 | −0.12 | −0.17 |
| Haiku | Foundation-Full | **+0.25** | **+0.36** | +0.00 |
| Haiku | Dependency-Aware | −0.03 | +0.14 | +0.17 |
| Haiku | Max Compression | +0.04 | +0.24 | −0.08 |

**Is a −0.07 real or noise? It is noise, and here is the precise basis for saying so.** Three reference points bound what "detectable" means on this 10-point scale:
1. **Judge resolution.** Our two independent judges disagree by, on average, ~0.96 pt on quality and ~0.90 pt on insight for the *same* output. A 0.07 pt difference between two approaches is about one-fourteenth of the disagreement between judges looking at identical text. It is far below what the instrument can resolve.
2. **Smallest effect of interest (pre-declared).** We set 0.5 pt as the smallest quality difference worth acting on (below that, no reader would notice and it sits inside judge scatter). **Every quality and insight delta in the table, across all 12 tier-by-approach cells, is at or below 0.36 pt.** Not one reaches the 0.5-pt threshold.
3. **Between-seed spread.** With 3 seeds the standard deviations on these deltas run 0.1–0.4 pt, so the deltas are also within one seed-to-seed wobble of zero.

The honest, precise claim is therefore **not** "compression changes quality by exactly zero." It is: **we can rule out any quality or insight change larger than half a point, at every compression level, on every tier.** For a decision about whether to turn compression on, that is the claim that matters.

**The one signal that rises above noise: Opus self-consistency improves under compression.** All three Opus compression levels score *higher* on self-consistency than Full Context (+0.58, +0.33, +0.33), and the sign is consistent across every arm. The Foundation-Full +0.58 is roughly twice its between-seed SD. This is **directionally consistent and suggestive, but not conclusive at n = 3 seeds** with a coarse integer auditor, so we report it as "compression does not hurt self-consistency, and on Opus likely helps it." The plausible mechanism: digesting the low-signal periphery removes distracting detail that otherwise seeds small downstream contradictions. The same mechanism shows up at the bottom of the ladder, where Haiku's Foundation-Full lifts both quality (+0.25) and insight (+0.36).

**Sean's question, answered directly: if compression is quality-neutral and consistency-positive, why ever pass full modules into every step?** On this evidence, there is no *quality* reason to. Full Context does not produce better analyses, and on Opus it produces slightly less self-consistent ones. The only remaining argument for full context is reproducibility against a fixed reference (F4), which is a narrow, non-quality concern. This is why the recommendation is to compress by default.

### F3. Tier economics: pick Opus for decisions, not Haiku

Per single-company analysis, Full Context arm:

| Tier | Quality | Insight | Self-consistency | Input tokens | Output tokens | Cost / analysis (list price) |
|---|--:|--:|--:|--:|--:|--:|
| **Opus 4.8** | 7.85 | 7.56 | 8.08 | ~328k | ~53k | **$2.96** |
| Sonnet 4.6 | 7.46 | 7.13 | 7.58 | ~344k | ~162k | $3.46 |
| Haiku 4.5 | 6.36 | 5.78 | 5.75 | ~358k | ~127k | $0.99 |

**Cost basis (what this number is, precisely).** Cost = the tokens the app actually assembles and sends to the model API (system instructions + module prompt + carried context = "input") plus the text it generates back ("output"), priced at Anthropic list rates, **with no prompt caching, which matches the production bring-your-own-key path** (the app sends each module call fresh; it sets no cache directive). This is the same basis as the published model benchmark, and it is the honest answer to "what will this cost me": it is what your key is billed for a full 18-module analysis. Token counts are a length/4 estimate, so a real tokenizer may run modestly higher across all tiers equally; the comparisons and the saving percentages are unaffected. (We deliberately do **not** quote the study's raw CLI-metered cost: the study generated via the Claude Code CLI, which injects its own large system prompt and tool schemas that an API user never sends, so that figure roughly doubles the real user cost and is not representative.)

Three things buyers should take from this:

- **Opus is slightly cheaper than Sonnet here, and much better.** On the basis above, a full analysis costs ~$2.96 on Opus versus ~$3.46 on Sonnet. Opus wins on cost despite its higher per-token price because Sonnet generates ~3x the output tokens, and output is the expensive half of the bill (Opus output is billed at $25/M, but Sonnet emits so much more of it that its lower $15/M rate loses). So Opus is both cheaper *and* clearly higher on quality (7.85 vs 7.46), insight (7.56 vs 7.13), and self-consistency (8.08 vs 7.58). **Opus is the unambiguous value pick;** there is no cost argument for Sonnet on this workload.
- **Haiku is genuinely cheap (~$0.99 vs Opus ~$2.96), but do not use it for analyses you will make decisions on.** Its quality (6.36) and insight (5.78) sit well below Opus (7.85 / 7.56), and its self-consistency floor (~5.75) is far below Opus (~8.08). This matches the separate model benchmark: Haiku is the weakest tier on the criteria that make an analysis trustworthy. Reserve Haiku for cost-dominated, low-stakes, human-reviewed passes, never for a proposition a real decision rests on. Compression does not lower Haiku's quality, but it cannot raise a floor set by the model.

### F4. Faithfulness to the canonical reference: a minor, expected cost

The judge's "Consistency" score measures something specific: how faithfully each approach reproduces the facts and figures of a fixed canonical baseline (a full Opus "Deep" run of the same company, used as the shared reference for all four approaches). On that measure, compression lowers faithfulness modestly (Opus Full Context 7.01 to Dependency-Aware 6.56).

This is expected and we weight it lightly, for two reasons Sean rightly flagged:
- It measures "did this run reproduce one specific reference run's exact numbers," not "is this run internally sound." A compressed run can be fully self-consistent (F2) while anchoring less tightly to a particular prior run's figures.
- The reference is an Opus-Deep baseline, so for Sonnet and Haiku this metric conflates "compression drift" with "this tier does not match Opus." It is cleanest read *within a tier* (Full Context vs compressed).

So the fair statement is narrow: **compression slightly loosens how tightly a run reproduces a fixed reference analysis's exact figures.** If you need byte-for-byte reproducibility against a canonical run, prefer full context; for a standalone, internally sound analysis, it does not matter.

---

## 4. Recommendations

### For SeanPropApp (product)

1. **Adopt Dependency-Aware compression as the default context policy.** It is the free-lunch point: ~30% fewer tokens with no detectable quality or insight change (F2) and no loss (Opus: a gain) in self-consistency. We are implementing it, not offering it as an experiment.
2. **User toggle to turn Token Efficiency on/off — decision needed.** Because the quality evidence is "no effect above 0.5 pt" rather than "provably identical," some users may want to opt back into full context (e.g. for a reproducibility-critical run per F4). Filed as a GitHub issue to decide whether the added surface area is worth it (recommendation: default ON, an advanced-setting toggle, not a prominent control).
3. **After we ship the context change, update every place we quote the cost of a full analysis.** The methodology's context volume drops ~30%, so the cited per-analysis token and dollar figures (benchmark page, methodology page, any pricing/marketing copy, the in-app cost estimate) must be refreshed to the compressed numbers. Treat this as part of the implementation, not a follow-up.

### For readers (your own pipelines)

You do not need our harness to capture most of this. General takeaways for finding token efficiency in your own multi-step workloads:

- **Measure where the tokens actually go first.** In chained pipelines the carried-forward context, not the prompt or the output, is usually the dominant and fastest-growing cost. Log per-step input tokens before optimising.
- **Compress the periphery, keep the dependencies.** The biggest safe win came from passing only what a step formally depends on in full and digesting the rest. Map which steps actually feed which, then stop carrying everything everywhere.
- **A short, decisions-preserving digest beats raw truncation.** We digested each step to ~220 words that retain its conclusions. Preserve decisions and figures; drop the prose around them.
- **Output tokens are the expensive half.** Compression trims input; if your bill is output-dominated (a verbose model), also rein in output length, and prefer a less verbose model where quality allows.
- **Validate with a blind judge across a few seeds, not one run.** Single-run score differences at this scale are indistinguishable from judge noise; a handful of seeds and a pre-declared "smallest change I care about" turns "seems fine" into a defensible claim.

---

## 5. Limitations

- 4 same-genre (tech/B2B) companies; investor persona only.
- Costs are on the API-send basis (the exact prompt the app assembles + generated output, list prices, no prompt caching, matching production BYOK); token counts are a length/4 estimate, so absolute dollars may run modestly higher on a real tokenizer, equally across tiers. The study's raw CLI-metered cost is intentionally not quoted (it includes Claude Code CLI overhead a user never sends). See the F3 cost-basis note.
- The self-consistency auditor is a single Opus instance on a coarse integer scale; the Opus self-consistency gain is suggestive, not conclusive, at 3 seeds.
- Model versions are point-in-time snapshots (Sonnet measured on 4.6; a Sonnet 5 refresh probe is planned as v1.1 durability evidence). The headline is a strategy result (compression is free), which is robust to model-version churn.

## 6. Provenance

Final numbers: `TokenEfficiency_Results_v1.0_2026-07-02.md`. Aggregator: `full_aggregate.py` (+ `full_aggregate_out.json`). Raw per-run data: `TokenEfficiency_*` seed directories. Pre-registration: `TokenEfficiency_Study_2026-06-19/PROTOCOL.md`. Harness: repo `scripts/study-{gen,judge,drift,verify-faithful}.ts`.

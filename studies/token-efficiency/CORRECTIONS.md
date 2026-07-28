# Corrections: Token Efficiency Study

This file is the authoritative record of published claims that later analysis changed.
Data files are never rewritten (see the integrity rules); corrections are recorded here
and linked from the affected slice.

---

## 2026-07-28: the study's own token cost was understated by roughly half

**What was published.** The study page stated the experiment "consumed roughly 50 million
tokens of generation and judging". That figure was written from recollection, not measured.

**What the measurements say.** Summed from every `measurements.jsonl` in this corpus:

| | Tokens in | Tokens out | Total |
|---|--:|--:|--:|
| Generation, 3,456 outputs across 4 models | 47,583,900 | 21,848,950 | **69,432,850** |
| Judging, 1,728 calls (864 per judge, two judges) | ~20,420,000 | ~432,000 | **~20,850,000** |
| **Total** | | | **~90,300,000** |

Generation is exact and reproducible from the published rows. Judging is an estimate:
judge calls are not instrumented, so per-call input is derived from the real byte sizes of
the fixed foundation reference plus the four arm outputs a judge receives, at roughly four
characters per token.

**Why it matters.** The figure appears in the passage arguing that repeating this study per
vendor is unaffordable, and therefore that ChatGPT tiers run uncompressed until measured.
Understating it by half weakens the very argument it supports, and a reader checking the
arithmetic against the published corpus would have found the discrepancy.

**No finding changes.** This is a cost-of-experiment figure, not a result. Every effect
estimate, interval and verdict in the study is unaffected.

Corrected on the study page to ~90 million, with the generation and judging split shown so
the number can be checked against this corpus rather than taken on trust.

---

## 2026-07-27: the "compression is free" headline was too strong

**What was published.** The study headline, and the `v1.0_2026-07-02` slice, stated that
dependency-aware compression cuts roughly 30% of tokens "with no measurable loss of
quality, insight, or self-consistency, on every Claude tier tested", and that compression
was "free through the entire ladder" with "no degradation edge found".

**What is now established.** Re-deriving every claim at a uniform 95% confidence level
finds a real, statistically significant quality cost to dependency-aware compression:

| Effect (Quality, 0 to 10 scale) | Estimate | 95% CI | Verdict |
|---|---|---|---|
| Dependency-Aware, pooled over 4 models | -0.20 | [-0.35, -0.06] | significant penalty |
| Dependency-Aware, excluding Claude Sonnet 5 | -0.17 | [-0.31, -0.03] | significant penalty |
| Core-Kept, pooled over 4 models | -0.03 | [-0.16, +0.10] | not established (free) |
| Core-Kept, excluding Claude Sonnet 5 | +0.02 | [-0.12, +0.17] | not established (free) |

**This is not merely the result of adding a new model.** The second row excludes Claude
Sonnet 5 entirely, leaving only the three tiers the `v1.0` slice itself measured, and the
penalty is still significant. The original claim was too strong on its own data.

**Insight is unaffected.** Both Core-Kept and Dependency-Aware remain statistically
equivalent to full context on insight at 95%. The correction is specific to quality.

**What replaces it.** Core-Kept (carry the six core research modules in full, digest the
rest) is the only strategy that is free on both quality and insight at 95%. It saves less
(roughly 15 to 20% of tokens against 26 to 31% for dependency-aware), and that difference
is the honest price of the stronger claim.

### Why the original reading differed

Three causes, in order of size:

1. **Mixed confidence levels.** The earlier analysis reported some claims at 90% and some
   at 95%. Several "free" verdicts rested on the looser level. Every claim is now derived
   at 95%, and this correction is what that costs.
2. **Equivalence stated as identity.** "No measurable loss" reads as "no loss". The
   defensible form of a null result is an equivalence bound: what the study can rule out.
   Where a bound is all that is established, it is now stated as a bound.
3. **A model that pays.** Claude Sonnet 5, added after the `v1.0` slice, pays a
   significant quality cost under *every* compression strategy tested, including
   Core-Kept (-0.20 [-0.35, -0.05]). No compression tested is free on Sonnet 5. That
   widens rather than creates the correction, per the second row above.

### Other findings that did not survive at 95%

Recorded so the corrected record is complete, not only where it is convenient:

- The fact-heavy module penalty (-0.23 Quality) has a confidence interval touching zero
  and is no longer an established finding. It is reported as a suggestive pattern.
- Claude Haiku 4.5 gains under Core-Kept (+0.22 Quality, +0.32 Insight) are not
  established at 95%.
- Most module-level cells that previously carried significance marks do not clear 95%.

### Findings that strengthened

- Claude Opus 4.8 shows a significant *improvement* in internal cohesion under Core-Kept
  (+0.58 [+0.08, +1.09]), the study's only measured 95% improvement.
- The quality of the first module correlates with downstream insight at r = 0.59
  (t = 4.91), a larger effect than any compression strategy, model choice, or module
  grouping measured here.

### Scope of the `v1.0_2026-07-02` slice

Unchanged and still valid as data: it covers Claude Haiku 4.5, Claude Sonnet 4.6 and
Claude Opus 4.8, four companies, three seeds, four context arms. Its measurements and
verdicts are not affected by this correction. Its *interpretation* is superseded by the
table above.

### Arm naming

Arm labels were standardised after `v1.0` was published. The `v1.0` manifest uses the
original names; both are given here so the data remains joinable:

| Code | `v1.0` label | Current label |
|---|---|---|
| `control` | Full Context | Full |
| `T2` | Foundation-Full | Core-Kept |
| `T3` | Dependency-Aware | Dependency-Aware |
| `T1` | Max Compression | Compact All |

"Max Compression" was renamed because it collided with a model-tier name and because the
strategy *minimises* carried context, which the word "max" obscured.

### Reproducing the corrected numbers

`v1.5_analysis/stats.py` recomputes every figure in this correction from the raw verdicts,
measurements and drift audits. It prints the full result set, including the intervals
above. The `--exclude` path reproduces the excluding-Sonnet-5 row specifically.

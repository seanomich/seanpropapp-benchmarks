# Token Efficiency Study

**How much of a chained pipeline's carried-forward context can you compress before analytical quality, insight, or self-consistency degrade?**

SeanPropApp runs 18 chained analysis modules where each reads the ones before it. Re-reading that prior context is the large majority of the token bill. This study measures how far that context can be compressed before the analysis gets worse.

## Headline

All claims below are derived at **95% confidence**.

Compressing the context a chained pipeline carries forward saves 15 to 31% of tokens.
**Insight is statistically unaffected** by the two moderate strategies. **Quality is not
uniformly free:**

| Strategy | What it carries | Token saving | Quality effect (95%) |
|---|---|---|---|
| Core-Kept | six core research modules in full, rest digested | 15 to 20% | free (-0.03, CI spans zero) |
| Dependency-Aware | declared dependencies in full, rest digested | 26 to 31% | **penalty -0.20 [-0.35, -0.06]** |
| Compact All | every prior module digested | 28 to 33% | not established (-0.16, CI spans zero) |

**Core-Kept is the only strategy free on both quality and insight.** Dependency-aware
compression buys roughly ten more percentage points of saving at a small but real quality
cost, and that penalty holds even with Claude Sonnet 5 excluded (-0.17 [-0.31, -0.03]).

Two findings worth carrying beyond this app:

- **Claude Sonnet 5 pays under every strategy tested**, including Core-Kept. The strongest
  model measured, Claude Opus 4.8, shows no established penalty at all and a significant
  *improvement* in internal cohesion under Core-Kept (+0.58). Compression sensitivity does
  not track model strength.
- **The first module matters more than any compression choice.** Quality of step one
  correlates with downstream insight at r = 0.59, a larger effect than any strategy, model,
  or module grouping measured here.

A previously published "compression is free on every tier" headline has been corrected;
see [`CORRECTIONS.md`](CORRECTIONS.md) for what changed, why, and what did not survive.

Full narrative and charts: https://seanpropapp.com/benchmark/token-efficiency

## Slices

| Slice | Date | Models | Status |
|---|---|---|---|
| [`v1.0_2026-07-02`](v1.0_2026-07-02/) | 2026-07-02 | Claude Haiku 4.5, Claude Sonnet 4.6, Claude Opus 4.8 | published; interpretation superseded |
| [`v1.5_analysis`](v1.5_analysis/) | 2026-07-26 | adds Claude Sonnet 5 | analysis and method only, not a data slice |

Each slice is a point-in-time snapshot. **Old slices are never overwritten**, so the `v1.0`
measurements stand exactly as published; where later analysis changes what they mean, the
change is recorded in [`CORRECTIONS.md`](CORRECTIONS.md) rather than edited into the data.

Note on arm names: `v1.0` labels `T2` as "Foundation-Full" and `T1` as "Max Compression".
Those are now **Core-Kept** and **Compact All**. The codes are unchanged, so the data
remains joinable.

## Run this analysis yourself

These numbers come from an 18-module analysis you can run on any company. SeanPropApp is
bring-your-own-key, so you pay your provider directly and the app never sees your content:
**[seanpropapp.com](https://seanpropapp.com)**. The
[methodology](https://seanpropapp.com/methodology) is published in full, and the
[benchmark pages](https://seanpropapp.com/benchmark) carry the narrative behind this data.

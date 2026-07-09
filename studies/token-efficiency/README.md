# Token Efficiency Study

**How much of a chained pipeline's carried-forward context can you compress before analytical quality, insight, or self-consistency degrade?**

SeanPropApp runs 18 chained analysis modules where each reads the ones before it. Re-reading that prior context is the large majority of the token bill. This study measures how far that context can be compressed before the analysis gets worse.

## Headline

Dependency-aware compression (carry only each module's declared dependencies in full, digest the rest to ~220 words) cuts **~30% of the tokens with no measurable loss of quality, insight, or self-consistency**, on every Claude tier tested. On Opus it slightly *improves* self-consistency.

The precise, defensible claim is not "quality is identical" but **"we can rule out any quality or insight change larger than half a point on a 10-point scale, at every compression level, on every tier."**

Full narrative and charts: https://seanpropapp.com/benchmark/token-efficiency

## Slices

| Slice | Date | Models | Status |
|---|---|---|---|
| [`v1.0_2026-07-02`](v1.0_2026-07-02/) | 2026-07-02 | Haiku 4.5, Sonnet 4.6, Opus 4.8 | published |

A **Sonnet 5 refresh (v1.1)** is planned as durability evidence: Sonnet 4.6 was materially more verbose than Opus, which is what makes Opus the value pick on cost today; Sonnet 5 could change that, so it is worth re-measuring on the same fixed inputs.

Each slice is a point-in-time snapshot. Old slices are never overwritten; refreshes append as new dated siblings.

DIGEST — Value Stack Module

**Current chain (pre-close):**
- End customer (mid-market/enterprise SaaS): pays est. $80K-180K/yr combined (analytics + feature-flag tools); gets faster releases, lower rollback risk, shorter build-measure-learn loop.
- LaunchDarkly + Statsig capture flagging/experimentation spend: est. combined $400-600M ARR category.
- Pendo, Amplitude, Mixpanel capture analytics spend.
- OSS (Flagsmith, Unleash, GrowthBook): near-zero revenue, but caps commercial pricing.
- SIs: small enterprise-tier services layer.
- Cloud infra (AWS/GCP/Azure): thin, fixed margin regardless of winner.

**Deal thesis:** Pendo+LaunchDarkly = combined analytics+release-control layer, creating a "unified event stream" (flags+usage joined at record level) — doesn't exist at scale today, not even in Statsig's native bundle.

**Layer table (key figures):**
- Focused Applications (Statsig et al.): est. $100-150M ARR, fast-growing; near-term winner.
- System of Record/Context (enterprise/regulated): est. $1.5-2B budget pool; Pendo+LD claim "unearned" — VP Eng JTBD fit only 2/5.
- **Verdict: Pendo+LD today = Commodity Application SaaS bundle attempting to become Vertical SaaS with Real Moat, NOT yet System of Record.** Unified data model ("one data model") explicitly cut from v1 per Gap Analysis.

**Part B — Code Cost Curve** (cost of equivalent code halves ~every 12mo):
- Cheaper: single-env flags, % rollouts, tooltip builders, basic dashboards (= Commodity layer).
- More valuable (not AI-replicable): cross-account benchmarking (LD's real differentiator vs Statsig), audit/compliance trails, 100+ SDK ecosystem, true unified event stream.
- Timeline: 12mo = pricing pressure live now; 24mo = if unified model not shipped (Gap Analysis: 12-18mo), positioning collapses to "two products, one invoice," Statsig wins mid-market on price; 36mo = squeezed both ends if moat unbuilt.

**Part C — Winners/Losers (1-3yr):** Winners: Statsig, OSS (price); Pendo+LD conditional on shipping moat on schedule. Losers: WalkMe (slow under SAP), Split/Harness (no bundle counter); in-house flag-building teams (near-term, reversible via Jevons).

**Part D — Jevons Paradox:** cheaper code → more releases → more tooling demand, but Pendo+LD's commodity core risks losing that demand to Statsig/OSS/DIY unless unified model, compliance, benchmarking become the differentiator.
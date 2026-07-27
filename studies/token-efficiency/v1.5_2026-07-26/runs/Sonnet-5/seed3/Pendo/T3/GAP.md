**Gap Executive Summary**

The gap between the Future Press Release and Pendo/LaunchDarkly today is large: the press release promises same-day, causal flag-to-outcome visibility and AI model-version tracking, but today the two products are unconnected point solutions with no joined data model, no combined pricing SKU, and no validated evidence that PM and engineering budgets will consolidate. Feasibility (can we build the join) is a 12-24 month problem; desirability (will buyers pay for causality vs. convenience) and viability (will procurement fund one line, not two) are both unproven, per the Discovery & Validation Plan. Critical path: ship a credible co-located dashboard fast to capture cross-sell revenue, while the causal engine is built in parallel; if the causal model slips past ~12 months, Harness's existing combined suite wins the enterprise segment and the deal caps out as packaging, not platform. This deal CAN create a stronger platform and a more defensible position, but only if the causal join ships; absent it, this is bundling, not a moat.

**Minimum Sellable Product (MSP)**

In: single sign-on/co-located UI showing LaunchDarkly rollout status next to Pendo usage/NPS for the same release, on one screen; bundled MAU-tier invoice for existing dual-customers; manual/scheduled data sync (not real-time) between the two datasets; basic rollout-to-adoption correlation (not proven causation). Out: automated causal attribution engine, AI Configs/model-version joined tracking, OpenFeature/non-LaunchDarkly interoperability, EMEA compliance re-certification, net-new-logo combined SKU. This MSP is sellable to the highest-accessibility segment already identified (existing dual-customers) at the price of "one invoice, one screen," not "proven ROI."

**Effort and Risk for Critical Gaps**

*Causal flag-to-outcome data model* (feasibility gap): Effort **XL**. Risk: engineering underestimates data-model complexity across two independent schemas; if it misses ~12 months, the entire bolder positioning and enterprise-upside case collapses. Without it: still launchable as MSP co-located dashboard, but enterprise-suite thesis and multiple-expansion narrative do not hold.

*Budget/procurement consolidation into one SKU* (viability gap): Effort **L**. Risk: procurement never funds one line, both teams retain separate contracts, cross-sell ARR flattens. Without it: still launchable, sold as two contracts with a shared login, weaker but real value.

*AI Configs / model-version joined tracking* (desirability gap, smallest segment): Effort **M**. Risk: over-invests in the smallest, most emerging TAM segment before core loop is proven. Without it: fully launchable; defer to v2.

*OpenFeature/non-LaunchDarkly interoperability*: Effort **M**. Risk: Platform/Integration Engineer persona defects before combined value is felt. Without it: launchable for LaunchDarkly-native accounts only; narrows addressable base.

*EMEA data residency/compliance certs*: Effort **S-M** (mostly documentation/audit, not build). Risk: blocks EMEA deals outright if unresolved. Without it: launchable in NA only for v1.

**What Can We Cut from v1? What's Non-Negotiable?**

Non-Negotiable: co-located dashboard joining flag rollout and usage/NPS for the same release; single invoice for dual-customers; basic correlation view. Cut from v1: causal attribution engine (defer to v2, gated on the 12-month feasibility test), AI Configs/model-version tracking, OpenFeature interoperability, net-new enterprise SKU. Gray zone: whether "correlation" language is honest enough to sell now, or whether marketing will overstate it into the "causal" claim before it's built; whether EMEA is excluded entirely from v1 or soft-launched pending compliance sign-off.

**Gap Analysis Table**

| Press Release Claim | Current Reality | Gap Severity | Action Required |
|---|---|---|---|
| Same-day causal rollout-to-outcome answer | No joined data model; two separate products/schemas | Critical | Build |
| Combined MAU-tier billing, single contract | Separate contracts, separate budget owners | Critical | Build/negotiate internally |
| AI model-version joined tracking (AI Configs) | LaunchDarkly AI Configs exists standalone; no Pendo join | Major | Build (defer) |
| Native interoperability beyond LaunchDarkly | LaunchDarkly-only; OpenFeature users excluded | Major | Partner/build |
| EMEA data residency/compliance certs confirmed | Unconfirmed (SOC2/GDPR status pending account-team check) | Minor-Major | Buy/verify (audit) |

**Sources**
- IDEO Desirability/Feasibility/Viability framework: https://designthinking.ideo.com (used to separate the causal-model feasibility gap from the budget-consolidation viability gap and the AI Configs desirability gap)
- Prior modules: Future Press Release, Discovery & Validation Plan, Competitive Landscape, Market Sizing & TAM (gap baseline and effort/risk judgments)
The gap between the July 2028 press release and today is wide but not uniform: the product-org-facing claims (rollout-to-adoption linkage, sprint planning on evidence) require a data integration that does not yet exist, while the engineering-facing and AI Config claims require both a product build and an unproven willingness-to-adopt from a persona JTBD flagged as having "no felt need." The critical path runs through one asset: an API-level, bidirectional data model linking flag events to usage events, not a UI dashboard bolt-on, since Statsig already ships that natively (per [Competitive Landscape] Part C) and a stitched-together UI integration would not clear that bar. Everything else in the press release (AI Configs, the predictive "credit bureau" dataset, unified governance, bundled pricing) is sequenced behind that core integration and can slip to v2/v3 without collapsing the deal thesis.

**Minimum Sellable Product**

The MSP is a bidirectional data pipeline (API and webhook based, not UI-only) that tags Pendo usage events with the LaunchDarkly flag/rollout stage that shipped them, surfaced in a single Pendo dashboard view, sold as an add-on to existing joint or single-product accounts. Buyer: CPO/VP Product only, the one persona scoring 5/5 fit with confirmed pain (per [Jobs To Be Done]). In: basic flag-to-usage tagging for boolean and percentage-rollout flags; historical backfill for the prior 90 days only; standard SDK-based setup (weeks, not months). Out: AI Config/LLM telemetry, predictive flag-to-outcome benchmarking, unified cross-product governance/access controls, bundled single-invoice pricing, and any GTM motion requiring joint CPO/VP Engineering sign-off. A customer paying for both products separately today should be able to buy this as an incremental line item without a re-negotiated contract.

**Effort and Risk, Critical Gaps**

*API-level flag-to-usage data model* (Critical): XL effort. Requires a shared event schema across two previously independent codebases and data pipelines. Key risk: integration takes long enough that Statsig's native architecture widens its lead before this ships. Without it: no credible v1 exists; this is the one gap that cannot be skipped.

*Unified governance/access controls across products* (Major): L effort. Key risk: enterprise buyers (the highest-ACV segment) will not adopt without single-sign-on and combined audit trails; building this wrong creates a security review failure late in a sales cycle. Without it: v1 can still launch into mid-market/PLG accounts (the beachhead), just not enterprise.

*Bundled pricing and packaging* (Major): M effort, mostly commercial/legal, not engineering. Key risk: getting packaging wrong locks in a discount structure that undercuts LaunchDarkly's existing usage-based revenue. Without it: v1 can launch as two separately-priced products with a technical bridge; bundling is a commercial optimization, not a launch blocker.

*AI Config usage telemetry* (Major, but treat as v2): L-M effort. Key risk: building for a persona JTBD calls "nascent" burns critical-path engineering time better spent on the core data model. Without it: v1 launches fine; this is the deal's option value, not its near-term revenue.

*Predictive flag-to-outcome dataset ("credit bureau" positioning)* (Critical for the bold vision, not for MSP): XL effort, multi-year. Key risk: none of this is buildable without years of joint customer usage; claiming it externally before it exists invites diligence and credibility risk. Without it: v1 launches; this claim should not appear in near-term customer-facing messaging at all.

**Non-Negotiable, Cut, Gray Zone**

Non-Negotiable for v1: API-level (not UI-only) flag-to-usage tagging; SDK-based setup under 4 weeks; data accuracy customers can independently verify against their own flag logs.

Cut from v1: AI Config/LLM cohort telemetry; the predictive flag-to-outcome dataset; unified single-invoice billing; any feature requiring VP Engineering to be a co-buyer.

Gray zone: how much historical backfill to offer at launch (90 days vs. full history is a cost/credibility tradeoff); whether to build minimal SOC2-equivalent joint governance now or defer entirely to v2, since enterprise accounts may stall without it but building it delays the core integration.

| Press Release Claim | Current Reality | Gap Severity | Action Required |
|---|---|---|---|
| Automatic flag-to-usage linkage, same week as ship | No confirmed integration exists between the two products today | Critical | Build |
| AI Config cohort telemetry by model version | LaunchDarkly's AI Configs is nascent; no usage-linkage exists | Major | Build (v2) |
| Predictive pattern data before shipping ("credit bureau") | No cross-client correlation dataset exists; requires years of data | Critical (long-term) | Build (v3+) |
| Unified data governance and access controls | Each product independently SOC2-compliant; no combined controls | Major | Build |
| Bundled single-invoice pricing | Pricing models (MAU-based vs. usage-based) are unreconciled | Major | Partner (finance/legal) |
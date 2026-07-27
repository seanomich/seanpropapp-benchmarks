**ICP Definition**

Target organization: mid-market to enterprise digital-native software company (500-5,000 employees), North America or Western Europe, Series C+ or public, with both a formal Product Management function and a platform/release engineering function running mature CI/CD. Currently a customer of Pendo, LaunchDarkly, or both; SaaS consolidation pressure and overlapping renewal dates are the clearest urgency signals. Budget holder is fragmented today: Pendo spend sits with VP Product/CPO, LaunchDarkly spend sits with VP Engineering/Platform. No single combined budget owner currently exists; this gap is itself a key deal risk (see Market Sizing).

**Personas Table**

| Persona (Role, Buy Influence) | Key Jobs & Pain Points | Fit (1-5) |
|---|---|---|
| VP Product / CPO (Buying Office, H) | Prove PLG ROI, cut tool sprawl; largest accessible TAM segment (existing Pendo base). Lacks visibility into feature-rollout risk. | 4 - existing relationship, easiest cross-sell path |
| VP Engineering / Head of Platform Eng (Buying Office, H) | Safe progressive delivery, minimize deploy risk; controls second-largest segment (existing LD base, 5,000+ orgs). Skeptical of PM-oriented tooling, protective of SDK/architecture independence. | 2 - buyer mismatch risk flagged in prior module |
| CTO / CIO (Buying Office, H) | Vendor consolidation, fewer line items; owns largest but least accessible pool (net-new enterprise, $600-800M). Won't commit without proof of a unified data model. | 3 - large TAM, gated on integration maturity not yet built |
| Product Manager (Key User, M) | Ships features using usage + rollout data; today reconciles Pendo analytics against a separate LD dashboard manually. | 4 - clear daily workflow value once integrated |
| Platform / Release Engineer (Key User, M) | Manages flag lifecycle, kill switches, progressive rollout; has little reason to touch Pendo and will resist added deploy-pipeline friction. | 2 - integration must be additive, not intrusive |
| Integration Engineer / Agentic Tool Builder (Agentic/Integration, M) | Wires flags and telemetry into CI/CD and AI coding agents that gate rollouts programmatically; no unified API today. | 3 - emerging within 12 months; see note below |

LaunchDarkly's SDK is already embedded in agentic coding and CI/CD pipelines as the flag-gating layer for AI-driven deployments, a switching-cost moat Pendo would inherit rather than create. Within 12 months, expect this persona to matter more for retention (don't break the SDK workflow) than for net-new sales; agentic tool builders are unlikely to be a near-term revenue driver but are a real churn risk if integration adds latency or complexity to flag evaluation.

**Who Are We Missing?**

Two structural assumptions deserve challenge. First, the SAM definition (org needs both a PM function and a platform/release engineering function) may exclude a meaningful share of LaunchDarkly's actual base: many LD customers are engineering-led shops with informal or no dedicated PM function, meaning the "cross-sell LD customers into Pendo" segment ($150-200M in Market Sizing) could be overstated. Second, no FinOps or Procurement/Vendor Consolidation persona is represented, yet this buyer may be the realistic near-term budget unifier when the two functional VPs have historically bought independently. Also absent: a Security/Compliance persona (audit trail on who flagged what, for whom) relevant in regulated verticals where feature flags carry compliance risk, an underexplored angle given LaunchDarkly's enterprise skew.
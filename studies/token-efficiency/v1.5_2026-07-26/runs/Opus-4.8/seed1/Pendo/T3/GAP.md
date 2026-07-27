**Gap Executive Summary.** The press release vision (June 2028) is a single governed system where one flag exposure produces a trusted experiment verdict and a measured retention outcome with no manual reconciliation. Current reality is two separately bought, separately architected products: Pendo (analytics, guides, DAP) and LaunchDarkly (flags, progressive delivery), with no shared identity model, no reconciled experimentation engine, and no cross-customer benchmark dataset. The gap is significant but mostly integration and data-model work, not net-new invention; the critical path runs through a unified exposure-to-outcome data pipeline and a single trusted stats engine, both of which gate every differentiated claim. Until that pipeline exists, the offering is a bundle, not a platform, and competes on price against OSS flags plus cheap analytics.

**Minimum Sellable Product (MSP).** The minimum a customer would actually pay a premium for is a productized integration that ties LaunchDarkly flag exposure to Pendo adoption and retention for a single product area, delivering a same-day experiment verdict from one reconciled stats engine. In: shared user/account identity resolution across both SDKs; exposure events flowing into Pendo analytics; one experimentation verdict (no two conflicting numbers from two tools); a single dashboard showing exposed-to-adopted-to-retained for a chosen feature; existing enterprise governance (SOC2 Type II, SSO, RBAC, audit) spanning both. Out: cross-customer benchmarks, agent-ready APIs as a headline, full enterprise-wide rollout, HIPAA/FedRAMP, and the "system of record for outcomes" framing. The MSP is credible because it removes the two-week, three-tool reconciliation pain for one real workflow. That is the smallest unit a CPO or Director of Growth signs for.

**Effort and Risk for Critical Gaps.**

Unified exposure-to-outcome data model (identity stitching across SDKs): **L**. Risk: identity mismatch produces wrong attribution, which destroys the "trusted verdict" brand on first use. Without it there is no credible v1; this is the one gap that cannot be skipped.

Single reconciled experimentation engine (resolve LaunchDarkly vs Pendo experimentation overlap): **L**. Risk: two engines yielding two different lift numbers reintroduces the reconciliation problem the deal claims to kill. Without it, v1 is still launchable but only as flags-plus-dashboards, forfeiting the premium.

Cross-product governance (audit, RBAC, residency across both planes): **M**. Risk: enterprise architecture/security blocks the deal on data-residency or audit gaps. Skippable for mid-market beachhead v1; mandatory before enterprise.

Cross-customer benchmark dataset (deepest moat): **XL**. Risk: multi-year to make proprietary and trusted; over-promising invites attribution-rigor challenges from every incumbent. Absolutely cuttable from v1; it is a v3 moat, not a launch feature.

Agent-ready APIs (low-latency eval, exported exposure events, webhooks): **M**. Risk: engineers bypass the UI to OSS flags plus warehouse if APIs lag. Partly cuttable; LaunchDarkly already exposes much of this, so v1 leans on existing surface.

**What Can We Cut from v1? What's Non-Negotiable?**

Non-Negotiable for v1: shared identity resolution; exposure events in Pendo; one reconciled experiment verdict; single closed-loop view for one product area; existing combined governance baseline (SOC2, SSO, RBAC, audit). Without these the customer is buying two tools they could stitch themselves.

Cut from v1: cross-customer benchmarks; "system of record for outcomes" positioning; HIPAA/FedRAMP; multi-product-area rollout; enterprise data residency beyond EMEA; agentic tool-builder as a headline.

Gray zone (flag for discussion): depth of agent-ready API in v1 (enough to retain DevEx without a full agent platform?); whether the single experimentation engine ships in v1 or v1.5 (the premium depends on it, but it is the heaviest build); and whether to gate v1 to mid-market only until governance hardens. These hinge on the unverified account-overlap and WTP findings from the Discovery plan.

**Gap Analysis Table.**

| Press Release Claim | Current Reality | Gap Severity | Action Required |
|---|---|---|---|
| One flag exposure to retention outcome, no reconciliation | Separate tools, no shared identity or exposure pipeline | Critical | Build |
| One trusted experiment verdict, same-day | Two potential experimentation engines (Pendo + LD), overlap unresolved | Critical | Build |
| Governed across eng, product, CS in one system | Governance exists per product, not unified across both planes | Major | Build |
| Proprietary cross-customer benchmarks | None today; dataset not assembled or trusted | Major | Build (long-horizon) |
| Agent-ready, API-first for programmatic use | LD APIs strong; Pendo exposure events not agent-first | Minor | Build/Partner |
| First loop live in 2 to 4 weeks | No productized integration; bespoke wiring today | Major | Build |

Sources
- [IDEO Desirability/Feasibility/Viability](https://designthinking.ideo.com) - DFV lens applied to MSP feasibility and gray-zone calls.
- [Amazon Working Backwards](https://www.aboutamazon.com/news/workplace/working-backwards) - press-release-vision baseline for the gap comparison.
- When Code Gets Cheap, What Comes After SaaS? (Sean O'Neill): https://www.linkedin.com/pulse/when-code-gets-cheap-what-comes-after-saas-sean-o-neill-kfsve/ - benchmark/data-model moat versus commoditized flag plane.
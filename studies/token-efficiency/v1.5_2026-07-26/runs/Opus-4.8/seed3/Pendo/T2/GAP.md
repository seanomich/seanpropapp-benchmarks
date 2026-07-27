**Gap Executive Summary**

The press release promises a single release-to-outcome data graph where a flagged release, its blast radius, and its downstream adoption and revenue are one queryable object. Current reality is two separately-owned products with two data models, two buyers, and zero fused schema: the deal as of close is co-selling, not a platform. The gap is significant but bounded; it is an integration and data-modeling problem, not a science problem. The critical path runs through one thing: producing a single, defensible flag-to-revenue number on real customer data, which gates whether this is a synergy re-rate or a base-hit consolidation.

**Minimum Sellable Product (MSP)**

The minimum a customer would actually pay a premium for, not just learn from: a unified release-to-outcome view for one workflow. **In:** LaunchDarkly flags and progressive delivery (unchanged, engineering-grade); Pendo analytics (unchanged); a fused identity/event join so a flag rollout maps to adoption metrics for the same user/account; one packaged dashboard showing "feature X, shipped under governance, drove Y adoption lift in segment Z"; a single contract and consolidated billing; retained enterprise governance (audit, RBAC, approvals). **Out of MSP:** full warehouse-native graph across all events, the governed agent API for programmatic flag changes, revenue/expansion attribution beyond adoption proxies, cross-product roadmapping, and any Pendo rebrand of LaunchDarkly's developer surface. The MSP is credible because it delivers the one thing no rival cleanly holds (governed release joined to adoption) without waiting for the full graph. It is sellable into the existing overlap base where both functions are already budgeted.

**Effort and Risk for Critical Gaps**

Unified data join (flag event to Pendo user/account): **L.** Risk: identity reconciliation across two ID schemes is messier than it looks, and a wrong join produces false ROI numbers that destroy trust. If not closed, there is no credible v1; co-sold bundles already exist from any reseller.

Defensible flag-to-revenue number: **M** (given the join). Risk: adoption lift is provable; revenue/expansion attribution is contested and a CFO may reject it. If not closed, sell on adoption-lift only and defer the CFO-grade claim; v1 is still credible to the CPO, just not yet to the CFO.

Engineering acceptance of a Pendo-branded platform: **M** (mostly GTM/packaging, not code). Risk: VP Engineering rejects "PM tooling" and blocks adoption even where product leaders want it. If not closed, keep LaunchDarkly's developer surface unbranded and co-equal; do not force consolidation of the engineering workbench in v1.

Governed agent API for programmatic flagging: **XL.** Risk: scope creep and a moving standard. Not required for v1; this is the v2/v3 moat extension, not table stakes.

**Non-Negotiable for v1**

The fused identity/event join; the single packaged release-to-adoption dashboard; retained LaunchDarkly engineering-grade delivery and rollback; retained enterprise governance; one contract. Without the join and the dashboard, the customer is paying a premium for two tools they could buy separately, and the entire thesis collapses to "two good tools, one invoice."

**Cut from v1**

Full warehouse-native unified graph; the governed agent API; revenue/expansion attribution beyond adoption; cross-product roadmapping integration; any rebrand of the developer experience; APAC localization. These are v2/v3 and do not gate initial premium-paying traction.

**Gray zone (flag for discussion)**

Whether v1 must carry a hard revenue number or can launch on adoption-lift alone; the positioning hinges on the CFO-grade claim, but forcing revenue attribution before it is defensible risks shipping a number sales cannot defend. Also gray: how much of LaunchDarkly's brand to preserve, a packaging decision that directly determines engineering acceptance. Both should be resolved against the Discovery Plan's cross-buyer win-rate test before pricing the platform premium.

Using IDEO's Desirability/Feasibility/Viability lens: desirability and feasibility for the MSP are reasonable (daily users feel the pain; the join is buildable); viability is the open question, because it depends on a single budget owner funding both, which remains unvalidated.

**Gap Analysis Table**

| Press Release Claim | Current Reality | Gap Severity | Action |
|---|---|---|---|
| One queryable release-to-outcome object | Two separate data models, no fused schema | Critical | Build |
| Single budget owner funds product + engineering | Split buyers (CPO vs CTO), unproven shared budget | Critical | Validate, then Partner internally |
| Feature-level ROI as one governed number | Manual stitching across tools; revenue attribution unbuilt | Major | Build |
| Engineering trusts the unified platform | LaunchDarkly trusted; Pendo-brand risk untested | Major | Build/GTM packaging |
| Governed agent API for programmatic flags | Does not exist | Minor (v2) | Build later |

Sources
- IDEO Desirability/Feasibility/Viability: https://designthinking.ideo.com - feasibility/viability framing for the MSP.
- Amazon Working Backwards: https://www.aboutamazon.com/news/workplace/working-backwards - press-release-as-hypothesis basis for the gap.
- Prior modules (Future Press Release, Competitive Landscape, JTBD, Discovery & Validation Plan) - the unified-graph claim, cross-buyer risk, and the flag-to-revenue kill criterion.
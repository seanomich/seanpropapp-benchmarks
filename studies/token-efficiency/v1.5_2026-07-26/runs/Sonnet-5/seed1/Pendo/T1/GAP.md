The Future Press Release describes a genuinely unified "product delivery cloud": one event stream, one contract, enterprise-grade governance matching standalone LaunchDarkly. Today, pre-close, Pendo and LaunchDarkly are two separate codebases, two data models, two buyer motions (PM vs. VP Engineering), and no shared billing or entitlement system. The gap is large but not undifferentiated: a mid-market bundling layer (single contract, shared login, side-by-side reporting) is buildable in months; the "one true unified event stream" and enterprise-governance-parity claims are 12-24 month efforts, not integration tasks. Applying IDEO's Desirability/Feasibility/Viability lens: desirability (CPO fit 4/5) and feasibility of a UI-level bundle are both strong today; feasibility and viability of the "one data model" claim are the parts still unproven and should not be sold as present-tense fact.

**Minimum Sellable Product (MSP)**
In: one contract, one renewal date, blended invoice; SSO/single login; side-by-side (not merged) dashboard showing analytics next to flag status; existing LaunchDarkly SDKs/API and existing Pendo analytics untouched; consolidated customer success motion for mid-market accounts already running both tools.
Out: single unified event schema, new cross-product governance/audit layer, VP Engineering-targeted enterprise sales motion, blended usage-based pricing engine, any "one data model" claim.

**Effort and Risk for Critical Gaps**
Unified event stream (flags + analytics): effort XL. Risk: shipping only a UI wrapper leaves Pendo behind Statsig's already-live native bundle. If not closed: still launch, but position as "connected," not "unified," and drop any one-data-model claim from customer-facing copy.
Enterprise governance/audit parity: effort L. Risk: enterprise VP Eng logos default to Statsig/OSS if compliance depth doesn't hold at Pendo's layer. If not closed: MSP is unaffected (mid-market doesn't require it); only blocks enterprise-engineering expansion.
VP Eng buyer acceptance / enterprise motion: effort L, mostly GTM build, not engineering. Risk: no committed enterprise budget owner, wasted sales spend against a persona JTBD-scored 2/5 for bundling. If not closed: launch MSP through the existing PM-led motion; treat enterprise as v2 optionality, not a v1 dependency.
Blended usage-based pricing/billing: effort M. Risk: billing rebuild delays time-to-cash and adds procurement friction. If not closed: launch with two line items on one invoice as an interim structure.
Cross-account benchmarking depth (LaunchDarkly's real differentiator): effort M. Risk: low if not marketed as a new day-one asset, since it already exists inside LaunchDarkly standalone. If not closed: no MSP impact.

**What Can We Cut from v1? What's Non-Negotiable?**
Non-Negotiable: single contract/invoice, SSO, cross-product reporting view, each product's existing SLA/SOC 2 preserved as-is (not merged).
Cut from v1: unified event schema, blended usage pricing engine, new enterprise governance layer, VP Eng-targeted sales motion, the "product delivery cloud" platform narrative itself.
Gray zone: how much dashboard-level integration is needed before calling the bundle "connected" rather than "two products sold together"; whether any re-certification is required for the bundle even without a merged backend. Legal/security should weigh in before MSP launch copy is finalized.

**Gap Analysis Table**

| Press Release Claim | Current Reality | Gap Severity | Action Required |
|---|---|---|---|
| One unified event stream (flags + analytics) | Two separate data models, no integration built | Critical | Build |
| Enterprise governance/audit matching standalone LD | Exists inside LD only, not extended to Pendo layer | Major | Build |
| Single contract, blended MAU + flag pricing | Separate billing systems, no blended metering | Major | Build |
| VP Eng accepts Pendo-owned platform | No enterprise-eng sales motion at Pendo today | Major | Partner/Build (GTM) |
| Preserves 100+ SDK ecosystem, CI/CD hooks | True today, LD product unchanged | Minor | None |
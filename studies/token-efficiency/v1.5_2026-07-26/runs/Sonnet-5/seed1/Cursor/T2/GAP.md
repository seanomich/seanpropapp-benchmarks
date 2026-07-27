**Gap Executive Summary**

The Future Press Release describes Cursor two years out with three enterprise-trust capabilities that do not exist today: per-team cost attribution, documented multi-provider audit trails, and formal compliance certification (e.g., SOC 2 Type II). Current reality, per the Competitive Landscape and JTBD modules, is a product with strong individual and team-level execution but no admin-grade governance layer. The gap is real but not existential: the harder-to-fake capability (multi-file agent reliability) already works and is the moat; what's missing is trust infrastructure, which is buildable, just not fast. Critical path runs through compliance certification (external, audit-gated, slowest lever) and cost attribution (internal, controllable), not through further agent capability.

**Minimum Sellable Product (MSP)**

A team-tier cost visibility dashboard (per-seat and per-project token spend, budget alerts, usage export) plus a published data-handling and sub-processor disclosure document naming OpenAI, Anthropic, and Google exposure. This is enough for a VP Eng or Platform lead to defend spend and for InfoSec to run a documented risk review, without requiring full SOC 2 Type II, which is audit-gated and cannot be compressed by engineering effort alone. In scope: self-serve admin console, written model-dependency disclosure, SSO, budget alerting. Out of scope: full per-call audit trails across every provider, formal certification, on-prem/VPC deployment, guaranteed agent-reliability SLA. This MSP is credible enough to win mid-market and non-regulated enterprise deals per the ICP module; it does not yet win finance, government, or defense accounts, where certification timing is outside Cursor's control.

**Effort and Risk for Critical Gaps**

- **Cost attribution dashboard** (Major). Effort: M. Risk: building the wrong granularity (team-level when buyers actually want per-project or per-agent-run) wastes a quarter. Without it: can still launch MSP using coarse team-level reporting, but CFO-grade defense (Elena Voss quote) is weaker.
- **Multi-provider audit trails / data-handling disclosure** (Critical). Effort: L. Risk: depends on OpenAI/Anthropic/Google exposing consistent logging APIs; Cursor doesn't control their roadmaps. Without it: InfoSec sign-off (Sandra Klein quote) stalls at pilot stage; deals cap below true enterprise scale.
- **Compliance certification (SOC 2 Type II)** (Critical). Effort: L-XL, calendar-bound (6-12+ months minimum for a Type II observation period, not compressible with headcount). Risk: false confidence that "starting the audit" equals "closing the gap" while sales promises certification prematurely. Without it: a documented, less formal security posture can still clear some deals; regulated verticals remain closed.
- **Governed pilot-to-company-wide rollout motion** (Major, GTM not product). Effort: M. Risk: unproven that closing the trust gap actually converts shadow-IT seats into signed enterprise contracts, per Discovery & Validation Plan assumption 1. Without it: revenue stays prosumer-weighted and multiple-compressing.

**What Can We Cut? What's Non-Negotiable?**

Applying IDEO's Desirability/Feasibility/Viability lens to separate must-have from nice-to-have:

*Non-Negotiable for v1*: cost dashboard (desirable to VP Eng/Platform per JTBD; feasible in one build cycle; viable because it directly unlocks budget defense) and written data-handling disclosure (feasible immediately, since it's documentation, not engineering; viable because InfoSec explicitly names disclosure as a blocker).

*Cut from v1*: full compliance certification, on-prem/VPC deployment, real-time per-agent-run audit granularity. All are desirable but not yet feasible on a credible timeline, and viability is uncertain since willingness-to-pay for them is unvalidated (Discovery & Validation Plan assumption 2).

*Gray zone*: how much audit-trail depth is "enough" before InfoSec will sign without full certification; whether to pursue SOC 2 Type I (faster, partial credibility) as an interim step versus committing resources directly to Type II. Desirable and viable if it works, but feasibility of a partial certification satisfying real buyers is unproven and needs discussion before committing engineering time.

**Gap Analysis Table**

| Press Release Claim | Current Reality | Gap Severity | Action Required |
|---|---|---|---|
| Per-team cost attribution dashboard live | Basic billing only, no admin cost console | Critical | Build |
| Documented audit trails across all model providers | No standardized disclosure; provider logging inconsistent | Critical | Build + Partner (provider API cooperation) |
| SOC 2 Type II and compliance certs achieved | No certification in place | Major | Buy (external auditor) |
| 4-8 week pilot-to-company-wide rollout motion proven | Adoption is ad hoc, individually expensed seats | Major | Build (GTM motion, not product) |
The gap between the Future Press Release vision and Pendo's current reality is substantial, not cosmetic. The press release claims a single-screen unified platform with native flag-to-usage correlation, same-day rollback decisions, and hours-to-minutes incident detection; today, Pendo and LaunchDarkly are two separately-coded, separately-sold products with no shipped integration beyond what the deal team could build in a marketing layer. Per the JTBD and Future Press Release modules, the critical path runs through one asset: a genuinely unified SDK/event schema, not two products under one badge. Using IDEO's Desirability/Feasibility/Viability lens, desirability is well-evidenced (the Product Manager's flag-exposure-in-analytics job is the cleanest validated need); feasibility is the open question, since Pendo has not previously executed a deep two-codebase merger at this scale; viability hinges on undisclosed customer overlap and whether PM/engineering budgets genuinely combine.

**Minimum Sellable Product (MSP)**

The MSP is a lightweight but real integration: LaunchDarkly flag state and exposure events surface natively inside Pendo's existing analytics views (and vice versa) via API, so a Product Manager can see "this flag, this cohort, this usage delta" in one screen without cross-referencing two tools. Both products keep their existing SDKs, contracts, and independent roadmaps (as the Future Press Release FAQ already commits to). No unified SDK, no AI-workload kill-switch, no regulated audit trail. This is sellable because it directly answers the one JTBD rated "Strong" with real customer-quote support (James Okafor), and it can ship faster than a full platform merge. It is not sellable as "the release-decision platform" the press release promises; it is sellable as "see flags and usage together," a materially smaller but credible claim.

**Critical Gaps: Effort and Risk**

Unified SDK/event schema: **XL**. Risk: two mature codebases with divergent data models; integration debt could take longer than the 12-24 month window assumed. Without it: still launch v1, but only as an API-level integration, not the "one platform" narrative; must soften press-release language accordingly.

Real-time usage-impact signal in the flag UI (the incident-response/kill-switch claim): **L**. Risk: requires streaming usage data into LaunchDarkly's UI within failure-relevant latency; false positives could trigger unwarranted rollbacks. Without it: v1 launches with delayed (not real-time) correlation; Priya Raman's "hours to minutes" claim becomes aspirational, not current.

Regulated audit-trail/RBAC parity: **L-M**. Risk: compliance-grade logging across two systems is a data-governance problem, not just engineering. Without it: v1 simply excludes regulated enterprise as a segment, consistent with that segment's already-low ICP fit.

AI-workload/agentic kill-switch: **M**, but low-confidence demand (labs-stage per JTBD module). Risk: building for an unvalidated need. Without it: no impact on v1 credibility; this is v2/v3 at earliest.

**Non-Negotiable, Cut, Gray Zone**

Non-negotiable for v1: flag-exposure data visible inside Pendo analytics; existing contracts/SDKs untouched; no forced re-instrumentation.
Cut from v1: unified SDK, AI-workload kill-switch, regulated audit trail, single merged pricing contract for all customers.
Gray zone: whether net-new (non-overlapping) customers get single-contract packaging pre-unification, and whether the platform-engineering buyer gets a direct sales motion before the SDK unifies, both need explicit team judgment calls before GTM.

| Press Release Claim | Current Reality | Gap Severity | Action Required |
|---|---|---|---|
| One unified platform, single screen | Two separate products, API-level integration only | Critical | Build |
| Same-day rollback via native flag-exposure in analytics | Manual cross-referencing across two tools today | Critical | Build |
| Detection time "hours to minutes" | No real-time usage-impact signal in flag UI | Major | Build |
| SOC 2 Type II certified; audit trail for regulated rollout | Certification exists; audit-trail feature not built | Major | Build/Partner |

**Sources**

- [IDEO Desirability/Feasibility/Viability](https://designthinking.ideo.com) - framework applied to gap prioritization
- Prior modules (Future Press Release, Jobs To Be Done, Customer Quotes) - source of press-release claims and current-state assumptions cited above
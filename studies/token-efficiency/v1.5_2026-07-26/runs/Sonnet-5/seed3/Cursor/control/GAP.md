**Gap Executive Summary**

The gap is significant but not fatal. The press release depicts a governed, auditable agent fleet with VPC/on-prem deployment, verifiable zero-retention guarantees, and an independently proven "twice as fast" velocity claim; current reality is a strong multi-file agent and Tab model sitting on top of a thin enterprise trust layer, with productivity claims that remain attitudinal, not benchmarked (per JTBD and Competitive Landscape). The critical path is narrow: ship contractual zero-retention terms and baseline SSO before the Security/IT gatekeeper's job goes unmet long enough to stall land-and-expand at the team level. Using IDEO's Desirability/Feasibility/Viability lens, desirability is largely proven in the beachhead; feasibility and viability are the open questions, concentrated entirely in the enterprise trust and supplier-dependency gaps below.

**Minimum Sellable Product (MSP)**

In: multi-file agent editing, Tab completion, VS Code-compatible IDE, self-serve individual signup, Team tier with basic SSO (not full FedRAMP/regulated certification), contractual (not yet third-party-audited) zero-data-retention terms for enterprise, and an admin console for basic tooling standardization. Out: VPC/on-prem deployment, SOC2 Type II or FedRAMP-equivalent certification, an owned/fine-tuned proprietary frontier model, enterprise-grade audit-trail governance, and any published "2x velocity" headline claim. The MSP is credible enough for the startup/scale-up beachhead and non-regulated enterprise to pay today; it is not yet credible for regulated, air-gapped buyers.

**Effort and Risk for Critical Gaps**

Verifiable zero-retention / VPC deployment: Size L. Risk: "verifiable" ultimately depends on Anthropic/OpenAI infrastructure cooperation, not just Cursor engineering. If not closed, v1 still launches credibly into the beachhead; regulated enterprise stays out of reach.

Independent productivity benchmarking ("twice as fast"): Size M. Risk: real pilot data may show smaller, inconsistent gains, undercutting the external claim. If not closed, launch with a softer, evidence-backed "faster PR cycles" claim instead of the headline multiple.

SOC2/FedRAMP-equivalent certification: Size L. Risk: certification timelines (6-12 months) sit outside engineering's control. If not closed, v1 launches fine into non-regulated enterprise; regulated verticals wait for v2.

Owned/fine-tuned frontier model reducing supplier dependency: Size XL. Risk: competing on ML infrastructure against better-capitalized suppliers (Anthropic, OpenAI) who control the underlying models. If not closed, v1 launches unaffected on the current API architecture; this is a 2-3 year moat question, not a launch blocker.

Enterprise audit-trail / admin governance at scale: Size M. Risk: partial governance may not fully satisfy the Platform/DevEx persona's standardization job. If not closed, launch with basic team config and defer deep audit trails to v2.

**What Can We Cut from v1? What's Non-Negotiable?**

Non-Negotiable for v1: multi-file agent quality, Tab completion, VS Code compatibility, self-serve signup, a basic Team/SSO tier, and contractual zero-retention language enterprise buyers can review today. Without these, neither the PLG beachhead nor a non-regulated enterprise deal closes.

Cut from v1: VPC/on-prem, FedRAMP-equivalent certification, an owned frontier model, full audit-trail governance, and any externally published "twice as fast" claim, defer to v2/v3 once benchmarked.

Gray zone: whether SOC2 Type I is sufficient for early enterprise approvals or whether Security leads will hold out for Type II; whether contractual (not independently audited) zero-retention language clears v1 buyers or only fully-certified terms will. Both require direct validation with Security/IT Compliance Leads, per the Discovery plan, before deciding scope.

**Gap Analysis Table**

| Press Release Claim | Current Reality | Gap Severity | Action Required |
|---|---|---|---|
| "Governed, auditable agent fleet" | Basic admin console; no formal audit trail | Critical | Build |
| Verifiable zero-retention / VPC | Contractual terms only; no VPC/on-prem shipped | Critical | Build + Partner (model vendors) |
| "Ships twice as fast" | Attitudinal pilot feedback; no independent benchmark | Major | Build (measurement), then Buy (3rd-party audit) |
| Model-agnostic, neutral layer | Fully dependent on Anthropic/OpenAI APIs | Major | Build (routing) + Partner |
| SOC2/FedRAMP-equivalent cert | Not yet certified | Major | Buy (certification service) |
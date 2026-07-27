**Gap Executive Summary**

The gap between the Future Press Release and today's Cursor is concentrated almost entirely in feasibility, not desirability: the JTBD module already confirms Fit=5 product-market pull with Staff/Senior Engineers, so the core agentic experience needs refinement, not reinvention. The critical path is enterprise trust infrastructure (SOC 2 Type II, data residency, IP indemnification, SSO/audit logging), none of which exist today, and all of which sit on the veto path of the CTO and Compliance personas (Fit=2). This is a moderate-to-severe gap: not a rebuild, but a 12-18 month build-out racing the next Copilot Enterprise renewal cycle. If the compliance layer isn't credible before that renewal window, the enterprise TAM ($2-3B per Market Sizing) stays closed regardless of engineering-side advocacy.

**Minimum Sellable Product (MSP)**

The MSP is not the full press-release vision. It is: reliable multi-file, cross-repo agent execution (already evidenced at Fit=5), IDE-agnostic onboarding, SSO and basic audit logging, a completed security questionnaire response process, and SOC 2 Type I with a published Type II roadmap. Pricing stays as-is (seat + usage). This is enough for a mid-market buyer (50-500 engineers, per ICP) to sign without full enterprise-grade compliance. It excludes the "neutral orchestration layer" positioning, any proprietary/fine-tuned model, per-merge metering, offline/air-gapped support, and full data residency. Those are vision-stage differentiators, not purchase blockers for the beachhead segment identified in Competitive Landscape.

**Effort and Risk for Critical Gaps**

- **SOC 2 Type II**: XL effort, 12+ months. Risk: delay lets a Copilot Enterprise renewal close without a Cursor bake-off. If not closed, v1 can still launch credibly for mid-market with Type I plus a committed roadmap; large enterprise stays out of reach.
- **Data residency**: L-XL. Risk: EU/regulated buyers blocked entirely. Without it, v1 is credible for US/global non-regulated orgs only, a real but survivable scope cut.
- **IP indemnification**: M. Risk: legal exposure if agent-generated code infringes; some enterprises refuse to sign without it. Without it, v1 can still launch, but loses the most risk-averse enterprise accounts.
- **SSO/admin controls, audit logging**: M. Risk: this is table-stakes procurement hygiene, not a differentiator; without it, deals stall regardless of product quality. Closer to non-negotiable than the others.
- **Context/orchestration moat hardening**: L. Risk: commoditization by Claude Code, Codex CLI, or OSS agents (Continue/Cline) closing the gap faster than Cursor deepens it. Not closing this erodes the Staff Engineer Fit=5 advantage that the whole MSP depends on.

**What Can We Cut from v1? What's Non-Negotiable?**

*Non-Negotiable*: reliable agent mode for cross-repo changes, IDE-agnostic setup, SSO, basic audit logging, SOC 2 Type I plus a public Type II commitment, a security-questionnaire response process. Without these, the CTO and Compliance personas cannot say yes, and the MSP fails at the gatekeeper stage identified across JTBD and ICP modules.

*Cut from v1*: "neutral orchestration layer" market positioning, proprietary or fine-tuned model, per-merge/output-based pricing pivot, offline/air-gapped deployment, full multi-region data residency, formal SOC 2 Type II (defer to v2 once the audit period completes).

*Gray zone*: IP indemnification (some prospects will hard-require it, others won't ask); which regions to prioritize for data residency first (EU vs. US public sector); whether to make a public model-roadmap commitment for investor narrative purposes even before any model work ships. These need explicit team discussion rather than a default answer.

**Gap Analysis Table**

| Press Release Claim | Current Reality | Gap Severity | Action Required |
|---|---|---|---|
| Enterprise governance, SOC 2, SSO, audit logging | None shipped; aspirational only | Critical | Build |
| Data residency for regulated buyers | Not addressed | Critical | Build/Partner (cloud infra) |
| IP indemnification for agent-generated code | Not addressed | Major | Build (legal/insurance partner) |
| Same-day cross-repo agent completion | Working at pilot scale, Fit=5 evidence | Minor | Build (hardening only) |
| Model-agnostic "neutral layer" positioning | True today by default (multi-API), not a built capability | Minor | none needed for v1 |

Applying IDEO's Desirability/Feasibility/Viability lens: desirability is validated for engineers, feasibility is the binding constraint (compliance build-out), and viability depends on closing that feasibility gap before the next enterprise procurement cycle forecloses the deal.
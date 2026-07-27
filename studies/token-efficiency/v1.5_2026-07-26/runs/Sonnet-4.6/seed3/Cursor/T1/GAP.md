**Gap Executive Summary**

The press release positions Cursor as a $500M ARR enterprise platform by June 2028, but the current product is a prosumer and SMB tool with strong technical bones and meaningful enterprise gaps. The distance between vision and reality is substantial but not insurmountable: the core differentiator (whole-codebase indexing) is already built, and the primary gaps are in compliance, go-to-market, and pricing architecture, not fundamental product capability. The critical path runs through the enterprise security suite first, then programmatic API, then direct sales. Delay on step one compresses all downstream milestones because every enterprise deal is gated on security review clearance before any other conversation begins.

**Minimum Sellable Product (MSP) for AI-Native Coding Environment**

The MSP is a Business-tier product with three additions to the current offering: SOC 2 Type II attestation, SSO/SAML integration, and basic audit logging. These three items, not the full agentic platform vision, are the minimum required for a VP Engineering at a Series B fintech to move a multi-seat contract through their IT Security team. Without them, every enterprise deal stalls at security review regardless of how strong the product performs in the developer demo. Compute-inclusive pricing, versioned API, multi-model routing, and direct enterprise sales are real priorities but they are v2 and v3 features.

**Effort and Risk for Critical Gaps**

**Enterprise Security Suite (SOC 2 Type II, SSO, audit logs, data residency)** - Effort: L. Risk: underestimating scope. SOC 2 Type II takes 6-12 months including the audit cycle, not just engineering build time. Can we launch v1 without it? No. This is the single gate blocking est 40% of large-enterprise spend. Every week of delay is a lost conditional LOI.

**Versioned Programmatic API (Agentic Builder tier)** - Effort: M-L. Risk: API contract stability. Once published, breaking changes alienate platform-tier buyers who represent the highest ACV expansion signal identified in prior modules. Can we launch v1 without it? Yes. The Agentic Builder segment is high-upside but not day-one revenue. Ship in v2 with a documented SLA.

**Direct Enterprise Sales Team** - Effort: XL (people, not code). Risk: sales motion mismatch. PLG-trained account executives cannot run a 6-month procurement cycle with a CISO in the room. Can we launch v1 without it? Partially. The first 5-10 enterprise deals can be founder or VP-led. Scaling past $50M ARR in enterprise requires dedicated headcount with skills the current PLG team does not have.

**Non-Negotiable for v1:** SOC 2 Type II, SSO/SAML, basic audit logging. Without these, enterprise sales does not exist. Also non-negotiable: the core indexing depth and multi-file agentic capability that justifies the premium over Copilot. These are the product.

**Cut from v1:** Versioned programmatic API, compute-inclusive pricing tier, multi-model routing, data residency outside US/EU. Each is a real product requirement, but none gates the first $10M-$20M of enterprise ACV. These belong in the v2 roadmap.

**Gray Zone:** Private-cloud and on-premise deployment. The ICP analysis flagged this as a hard disqualifier for regulated industries (financial services, healthcare, defense), but it is also an XL engineering and operational commitment. The team needs to decide: is the regulated-vertical segment in the 24-month plan, or a v3 bet? Shipping enterprise security without private-cloud captures the cloud-native regulated buyer (est 60% of the blocked segment) but leaves the remainder gated. Evaluate this using IDEO's desirability/feasibility/viability lens: buyers clearly want it (desirability confirmed), engineering cost is high (feasibility constrained), and the business case depends on whether the TAM justifies the investment against competing roadmap priorities (viability undecided). This is a judgment call with material revenue implications either way.

**Gap Analysis Table**

| Press Release Claim | Current Reality | Gap Severity | Action Required |
|---|---|---|---|
| Enterprise security suite (SSO, SOC 2, audit logs) ships within 12 months | SSO partial, SOC 2 gaps, audit logs absent | Critical | Build; start now |
| Versioned programmatic API for Agentic Builder | Agent mode exists; no documented versioned API or SLA | Critical (12-18 mo horizon) | Build; v2 priority |
| $500M ARR by June 2028 | est $100M ARR exiting 2024; PLG/SMB only | Major; achievable if enterprise unlocks | Sequence: security, then API, then sales |
| Multi-year enterprise contracts $100K+ ACV at scale | Unproven beyond early pilots | Critical assumption | Validate via conditional LOIs before full buildout |
| Model-agnostic routing | Anthropic + OpenAI concentration; no routing layer confirmed | Major | Build or partner; 18-month horizon |

**Sources**

- [IDEO Design Thinking - Desirability/Feasibility/Viability](https://designthinking.ideo.com) - framework applied to private-cloud build/defer decision in Gray Zone section
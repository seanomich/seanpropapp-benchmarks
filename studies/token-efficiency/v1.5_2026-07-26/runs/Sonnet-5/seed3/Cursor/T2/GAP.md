**Gap Executive Summary**

The Future Press Release imagines Cursor as a fully trusted, cost-predictable, model-neutral coding environment with enterprise security parity and headless CLI/CI-CD execution by mid-2028. Today's reality is narrower: the interactive IDE agent and model-routing differentiator already exist and work, but enterprise SSO/security maturity, usage-cost forecasting tooling, and headless/CLI agent APIs are all immature or absent. The gap is real but not existential, the core product thesis (model neutrality) is already true; what's missing is the trust and integration layer around it. Critical path: close SSO/security and cost-predictability gaps before the next Copilot renewal cycle, and decide deliberately on CLI/API scope before the Integration/Platform Engineer persona's tooling choices calcify around Claude Code or Codex CLI.

**Minimum Sellable Product (MSP)**

In: model-agnostic agentic multi-file execution in the IDE (already shipped), SSO/SAML with role-based admin controls and audit logging, a usage-cost cap and spend-forecasting dashboard for Platform/DevEx Leads, and a documented data-handling policy explaining how code reaches Anthropic/OpenAI/Google model APIs. Out: headless/CLI or CI/CD-triggered agent execution, on-prem/air-gapped deployment, autonomous pipeline agents. The MSP is "a trusted, cost-predictable, multi-model IDE agent an enterprise can get through security review," not "the operating layer software runs on." That distinction matters for credibility: overselling the CLI/operating-layer claim before it exists is the single fastest way to lose trust with a sophisticated technical buyer.

**Effort and Risk for Critical Gaps**

Enterprise SSO/SAML plus admin controls: **M**. Risk: security review stalls kill enterprise deals even when the product wins the technical bake-off. Without it, v1 can still launch credibly for SMB and self-serve, but the $3-5B enterprise segment stays closed.

Usage-cost caps and forecasting dashboard: **S-M**. Risk: unpredictable spend triggers the same 2025 pricing backlash again, this time with a Platform/DevEx Lead who has budget authority. This is not skippable; it is the specific objection blocking rollout approval identified in the ICP module.

Headless/CLI agent API parity: **L-XL**. Risk: permanent persona loss to Claude Code/Codex CLI once pipelines are codified around a competitor. If skipped for v1, the product is still credible for interactive IDE users; the Integration/Platform Engineer segment is simply deferred, not required for initial revenue.

On-prem/air-gapped deployment: **XL**. Risk: none if skipped, this segment was already excluded from SAM. Building it now would be premature scope.

**What Can We Cut? What's Non-Negotiable?**

Non-negotiable for v1: SSO/SAML and admin controls, usage-cost caps and forecasting, a written data-handling/security policy. Without these, the Platform/DevEx Lead and VP Eng/CTO personas (the actual budget holders) will not clear procurement.

Cut from v1: headless/CI-CD API, on-prem/air-gapped deployment, autonomous pipeline-triggered agents. These are v2/v3 items; deferring them does not block initial paid revenue from the SMB/mid-market beachhead.

Gray zone: a limited, read-scoped CLI preview (not full pipeline parity) for the Integration/Platform Engineer persona. Applying IDEO's Desirability/Feasibility/Viability lens: it is clearly *desirable* (this persona is actively defecting today per the JTBD module); it is *feasible* at limited scope within the M effort band rather than the full L-XL build; *viability* is the open question, a partial CLI surface may not be differentiated enough to retain this persona if Claude Code's parity is already good enough. This is a judgment call for the team, not a settled MSP inclusion, and should be resolved with direct discovery interviews (per the Discovery & Validation Plan) before committing engineering time.

**Gap Analysis Table**

| Press Release Claim | Current Reality | Gap Severity | Action Required |
|---|---|---|---|
| Enterprise security review: 3 weeks | SSO/SAML immature; reviews often stall a full quarter | Critical | Build |
| Mature CLI/CI-CD agent execution | IDE-only today; no headless parity | Critical | Build or partner (acquire CLI-native team) |
| Budget variance <5% via usage caps | Cost-cap/forecasting tooling nascent post-2025 backlash | Major | Build |
| est $1-1.5B ARR by 2028 | Current ARR trajectory unverified from primary sources | Major | Monitor, not a product gap |
| Model-neutral trust differentiator | Largely true today | Minor | Maintain, reinforce with security proof points |
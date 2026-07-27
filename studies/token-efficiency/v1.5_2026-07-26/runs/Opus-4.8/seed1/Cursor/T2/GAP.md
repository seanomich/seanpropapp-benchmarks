**Gap Executive Summary**

The June 2028 press release describes a governed, multi-model control layer where every engineer and AI agent writes, reviews, and ships code under SSO, audit, contractual no-train, and per-task cost caps. Cursor today is a best-in-class AI editor (VS Code fork on rented models) with viral bottoms-up adoption but unproven enterprise governance, an immature CLI/agent runtime, and undisclosed enterprise revenue mix. The gap is not the editor (already excellent), it is the governance and agent-task orchestration layer that converts developer love into defensible enterprise contracts. The critical path: ship credible enterprise governance and a stable agent surface before first-party CLIs compress margin (est 12 months) and Copilot defends the enterprise default.

**Minimum Sellable Product (MSP)**

The minimum a mid-market engineering org (50–500 engineers) would actually pay for at enterprise tier, beyond the loved editor:

In: centralized admin console with SSO/SCIM; contractual no-train guarantee plus SOC 2; audit logs of code/prompt egress; org-level billing with per-seat plus usage caps; basic team usage analytics (adoption, agent-task spend by team); multi-model routing the buyer can configure. This is the smallest bundle that lets a Security/Procurement gate say yes and a VP Eng fund a managed line item rather than tolerate shadow cards.

Out of MSP: full agent-task "system-of-record" orchestration, BYO-model/self-host, air-gapped deployment, deep code-context memory across all repos, advanced velocity attribution dashboards. These are v2/v3 differentiators, not entry tickets.

**Effort and Risk for Critical Gaps**

Enterprise governance (admin, SSO, audit, no-train, SOC 2): effort L. Risk: table-stakes parity with Copilot, not differentiation; slow build cedes enterprise default. Without it, no credible enterprise v1; prosumer-only thesis caps the est $29B valuation.

Mature CLI/agent runtime as orchestration layer: effort XL. Risk: competes directly with suppliers' own first-party CLIs (Claude Code, Codex, Gemini) who own model cost and pricing. Without it, v1 still launches as a governed editor, but the durable moat and agent-task revenue pool stay unsecured, the gravest long-term risk.

Multi-model neutrality as enforced data-sovereignty feature (not just routing): effort M. Risk: neutrality erodes if one model wins decisively. Without it, Cursor loses its sharpest wedge versus single-vendor tools; v1 is still viable but less defensible.

Proprietary code-context memory / system-of-record: effort XL. Risk: unproven that buyers value or trust it. Without it, v1 launches fine; this is the v3 moat, not a launch blocker.

**Non-Negotiable for v1**

Best-in-class editor and agent (already shipped); admin console with SSO; contractual no-train plus SOC 2; audit logs; org billing with usage caps; configurable multi-model routing. Without these the MSP is not fundable by the CTO or approvable by Security, the two veto/budget personas.

**Cut from v1 (defer to v2/v3)**

Full agent-task orchestration system-of-record; BYO-model and self-host; air-gapped/regulated deployment (already scoped out in ICP); cross-repo code-context memory; advanced velocity-attribution analytics; the "operating system for software creation" framing.

**Gray zone (team judgment call)**

Maturity bar for the CLI/agent surface: ship a "good enough" v1 CLI now to hold the agentic persona, or wait for parity with first-party CLIs and risk losing them. Flag for discussion. Also gray: how much neutrality to harden into an enforced sovereignty guarantee versus a configuration option.

**Internal FAQ (IDEO Desirability / Feasibility / Viability)**

Desirable: yes for the editor (revealed adoption), unproven for governed enterprise WTP and any neutrality premium versus the Copilot bundle. Feasible: governance is a known build (L); the XL risk is the agent runtime, where suppliers are also competitors. Viable: self-serve CAC is low, but LTV/NRR by segment is unknown, the single datapoint gating the thesis.

**Gap Analysis Table**

| Press Release Claim | Current Reality | Severity | Action |
|---|---|---|---|
| Governed control layer with SSO, audit, no-train, per-task cost caps | Strong editor; enterprise governance immature/unproven | Critical | Build |
| Every AI agent ships code via Cursor (agent-task orchestration) | CLI/background agents thin vs first-party CLIs | Critical | Build |
| Model-neutral data sovereignty as durable moat | Multi-model routing exists; not a hardened guarantee | Major | Build |
| Throughput per engineer up ~1/3, governed predictable cost | Velocity loved; ROI not validated by NRR/segment data | Major | Build (measure) |
| Enterprise rollout in 2–4 weeks | Bottoms-up self-serve; enterprise motion nascent | Major | Build/Partner |
| Proprietary code-context memory as switching cost | Limited cross-repo persistent memory | Minor (v1) | Build (defer) |

**Sources**
- IDEO Desirability/Feasibility/Viability: https://designthinking.ideo.com
- Amazon Working Backwards (PR-as-hypothesis): https://www.aboutamazon.com/news/workplace/working-backwards
- When Code Gets Cheap, What Comes After SaaS? (Sean O'Neill): https://www.linkedin.com/pulse/when-code-gets-cheap-what-comes-after-saas-sean-o-neill-kfsve/
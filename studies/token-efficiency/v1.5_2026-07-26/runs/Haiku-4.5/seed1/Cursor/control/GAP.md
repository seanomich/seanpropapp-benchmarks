**Gap Executive Summary**

The press release vision (June 2028) requires three critical capabilities not present today: API/CLI for CI/CD automation, enterprise infrastructure (SOC2, SSO, audit), and mature team collaboration features. These gaps total 12–18 months of engineering effort and represent the difference between a $50M niche product (speed only) and a $100M+ platform (speed + scale). The critical path is shipping API/CLI MVP by Q4 2026 to enable enterprise pilots and team adoption, followed by enterprise infrastructure in Q2 2027 and full team collaboration by Q4 2027. Without this sequencing, Cursor remains an individual developer tool and loses to Copilot's parity and enterprise distribution by 2028.

**Minimum Sellable Product (MSP)**

The MSP is a VSCode IDE delivering sub-500ms multi-model support (Claude, GPT, local), a team tier with shared prompt library and basic code review workflows ($500–1000/seat/year), and a production-ready REST API enabling CI/CD code generation. It includes basic audit logging for SOC2 compliance roadmap credibility but excludes: role-based access control, SSO, advanced velocity analytics, governance workflows, and agent orchestration. MSP is credible enough for engineering managers to pilot (teams 5–50) and for platform engineers to integrate into CI/CD. It signals "enterprise-ready within 12 months," which justifies larger budget conversations.

**Effort & Risk for Critical Gaps**

**API/CLI for CI/CD Integration (L, 4–6 months)**
Effort: Large. Risk: If latency or reliability suffers, API becomes a liability and delays enterprise GTM. If we DON'T build: Teams cannot automate code generation at scale; Cursor remains a developer IDE, not a platform; TAM ceiling is $50M (individual + small team only).

**Team Collaboration MVP (L, 6–9 months)**
Effort: Large. Includes shared prompts, basic code review, team chat context. Risk: Scope creep into full governance platform adds 6+ months. If we DON'T build: Teams fragment across Copilot + DIY; mid-market directors won't buy; revenue growth stalls at $50–75M.

**Enterprise Infrastructure MVP (M, 3–4 months)**
Effort: Medium. Basic SSO (SAML), audit logging, SOC2 roadmap. Risk: Security rigor takes longer than estimated; compliance audits add 2–3 months. If we DON'T build: Enterprise RFPs are rejected at gate; mid-market director personas (fit = 3 today) remain unreachable.

**Velocity Dashboards / Telemetry (M, 4–6 months)**
Effort: Medium. Basic metrics on code generation count, latency, model usage. Not required for v1 credibility but required for director-level ROI conversations. If we DON'T build: Directors lack quantified ROI proof; pricing authority stalls.

**Non-Negotiable for v1**
Sub-500ms latency (shipped). Multi-model switching (shipped). Team tier with shared context starting point. Roadmap clarity on API/CLI and enterprise features. These establish MSP credibility; without them, customers see Cursor as incomplete.

**Cut from v1**
Full API maturity (production-ready MVP only). Enterprise SSO (basic SAML/OAuth, not full federation). Advanced role-based governance. Agent orchestration. Integrated CI/CD pipeline builders. These move to v2 (2028+).

**Gray Zone**
API/CLI MVP vs v1.5: Ship production-ready subset (code generation, no agent loops) in v1, extend to agents in v1.5. Team collaboration scope: Minimal shared prompts and peer code review in v1, add approval workflows in v2. Enterprise features: Start with audit logging, roadmap SOC2 path clearly in v1, achieve certification by Q2 2027.

**Gap Analysis Table**

| Vision (2028) | Current Reality (2026) | Gap Severity | Action for MSP |
|---|---|---|---|
| API/CLI for CI/CD automation (Q3 2028 press release claim) | None; code generation trapped in IDE | Critical | Ship production-ready REST API for code generation by Q4 2026; agent orchestration deferred to v2 |
| Enterprise infrastructure: SOC2, SSO, audit logs (Q4 2028 claim) | No compliance features; self-serve only | Critical | Implement SAML, basic audit trail, SOC2 roadmap by Q2 2027 to unblock director-level pilots |
| Team collaboration: shared prompts, governance, code review | Minimal; team tier exists but lacks sharing | Critical | MVP in v1: shared prompt library + basic peer review; full governance deferred to v2 |
| Velocity dashboards + IDE telemetry for ROI measurement | No telemetry or metrics | Major | Ship basic metrics (generation count, latency, model mix) by Q3 2026 for manager ROI conversations |
| Revenue growth path: $35–65M ARR by 2027 | Est $15–30M ARR today | Major | Depends on API/CLI + team collaboration shipping on time; if delayed, TAM plateaus at $50M |

**Sources**

- When Code Gets Cheap, What Comes After SaaS?: https://www.linkedin.com/pulse/when-code-gets-cheap-what-comes-after-saas-sean-o-neill-kfsve/ (defensibility and moat durability)
- Amazon Working Backwards: https://www.aboutamazon.com/news/workplace/working-backwards (press release versus reality gap assessment)
- IDEO Desirability/Feasibility/Viability: https://designthinking.ideo.com (evaluation framework for MSP credibility)
- Prior modules: Competitive Landscape (Copilot parity risk, enterprise distribution gap); Positioning Statement (latency and model flexibility claims); Discovery & Validation Plan (team feature demand validation)
**Gap Executive Summary**
The press release imagines a June 2028 Cursor that is a governed, self-hostable platform running partly on owned/fine-tuned models with an SLA-backed agent/CLI surface. Today's reality is a beloved cloud-only editor renting frontier models, with thin enterprise governance and no proprietary model layer. The gap is significant but uneven: the loved agentic UX (the hardest thing to build) already exists, while the three defensibility pillars (owned models, sovereign deployment, programmable surface) are largely unbuilt. The critical path is enterprise/sovereign deployment plus a versioned agent surface; owned models are the longest, least certain pole and need not gate a credible v1.

**Minimum Sellable Product (MSP)**
The minimum a mid-market or regulated VP Eng would actually pay a premium for, today, is a governed enterprise tier of the existing agentic editor. In: the current codebase-aware Composer/Agent/Tab flow (already differentiated); SSO/SCIM, SOC 2, zero data retention, and admin analytics/policy controls; team-level seat management and acceptance/velocity reporting a VP Eng can defend in a board review; a documented (even if v1, non-SLA) CLI/agent endpoint. Out of MSP: owned/fine-tuned models (continue renting frontier APIs), fully air-gapped sovereign deployment, "accountable autonomy" reversibility guarantees, and hands-off autonomous engineering. The MSP sells governed velocity, not proprietary intelligence. It is credible because it monetizes the one thing rivals cannot quickly clone (the loved flow) wrapped in the trust controls that unlock the est $6-9B enterprise pool.

**Effort and Risk for Critical Gaps**

Owned/fine-tuned models on edit-acceptance telemetry: XL. Risk: capital/talent intensive, frontier labs out-iterate a fine-tune, acceptance-data advantage may not translate to cost or quality edge. Without it: yes, v1 still launches; margin and long-run defensibility stay exposed, but this is a v2/v3 bet, not a launch blocker.

Enterprise/sovereign deployment infrastructure: L (governance controls) rising to XL (true air-gapped). Risk: cloud-only architecture rework; security teams veto on data residency; Microsoft procurement gravity. Without it: a credible v1 still launches for digitally-native mid-market, but the regulated/sovereign slice of the top pool stays capped. SSO/SCIM/SOC2/zero-retention is non-negotiable; full air-gap can wait.

Versioned, SLA-backed agent/CLI surface: M for a documented v1 endpoint, L for SLA/versioning. Risk: this is exactly where Claude Code, Codex, and Amazon Q attack hardest and Cursor has no model/cost advantage; ship late and Agentic Tool Builders embed on model-owner CLIs, removing the last switching cost. Without it: launchable, but the most durable lock-in (pipeline dependency) never forms.

**Non-Negotiable for v1**
Existing agentic codebase-aware UX; SSO/SCIM, SOC 2, zero data retention; admin analytics and a board-defensible velocity/acceptance dashboard; a documented CLI/agent endpoint. Without these the VP Eng cannot justify spend over free bundled Copilot and Security will not clear the deal.

**Cut from v1**
Owned/fine-tuned models; fully air-gapped sovereign deployment; "accountable autonomy" (policy-checked, attributed, reversible agent actions) as a hard guarantee; cross-IDE coverage beyond the core editor. These are v2/v3 multiple-expanding bets, not initial-traction must-haves.

**Gray zone (flag for discussion)**
On-prem/in-network (VPC) deployment short of full air-gap: may be required to convert the first regulated logos, decide per target pipeline. SLA backing on the agent/CLI surface: an SLA accelerates pipeline lock-in but adds operational burden; judgment call on timing. Reversibility/audit logging: partial logging may suffice for v1 trust without the full "accountable autonomy" build.

| Press Release Claim | Current Reality | Gap Severity | Action Required |
|---|---|---|---|
| Runs partly on owned/fine-tuned models | Rents Anthropic/OpenAI frontier models; no owned layer | Major (defensibility/margin, not launch) | Build (v2/v3) |
| Self-hosted, in-network, zero data retention | Cloud-only; governance controls immature | Critical (gates enterprise pool) | Build, selectively Partner |
| SSO/SCIM, SOC 2, admin policy/analytics | Partial enterprise controls | Critical (Security veto) | Build |
| Versioned, SLA-backed agent + CLI surface | Surface largely unbuilt; rivals CLI-native | Critical (last switching cost) | Build |
| Agent actions policy-checked, logged, reversible | Aspirational; not shipped | Minor for v1 | Build (later) |
| Board-provable velocity (PR 4 days to under 1) | UX delivers speed; reporting/proof thin | Major (VP Eng ROI proof) | Build |

Against IDEO Desirability/Feasibility/Viability: desirability is proven (bottom-up love); the MSP de-risks viability (governed premium the VP Eng will pay) while deferring the lowest-feasibility bet (owned models) to v2.

**Sources**
- [Amazon Working Backwards](https://www.aboutamazon.com/news/workplace/working-backwards) - press-release-to-reality gap framing.
- [IDEO Desirability/Feasibility/Viability](https://designthinking.ideo.com) - risk-typing the MSP and deferred gaps.
- [When Code Gets Cheap, What Comes After SaaS? (Sean O'Neill)](https://www.linkedin.com/pulse/when-code-gets-cheap-what-comes-after-saas-sean-o-neill-kfsve/) - value-stack/data-moat basis for owned-model and surface gaps.
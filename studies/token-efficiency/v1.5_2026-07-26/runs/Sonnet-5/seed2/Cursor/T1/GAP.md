The overall gap between the Future Press Release vision and Cursor's current reality is large but not fantastical: the agentic multi-file editing and model-agnostic UX claims are already true today (per Competitive Landscape digest), but the governance layer (SSO, audit trail, on-prem), first-party CLI/API, and regulated-segment traction are entirely aspirational, with zero paying reference customers. The critical path runs through governance, not product polish: Cursor's defensibility thesis depends on shipping enterprise trust infrastructure before Microsoft bundling or Anthropic/OpenAI first-party CLIs close the window (12-24 months, per Competitive Landscape). This is a build-the-second-half-of-the-business problem, not a build-the-product-from-scratch problem.

**Minimum Sellable Product (MSP)**
The MSP is narrower than the press release: agentic Composer + model routing (already shipping) plus basic SSO/SAML and a queryable audit log of AI-generated code changes. This is sufficient to win mid-market (200+ dev) renewal-cycle deals against Copilot, because the buying trigger (per JTBD digest) is "governed AI spend," not full on-prem parity. Full on-prem deployment, a dedicated CLI/API product, and formal compliance certifications (SOC 2 Type II, FedRAMP-equivalent) are NOT required for the MSP; they gate the regulated segment ($2-4B, Low accessibility) but not the core $8-12B mid-market SAM. Applying IDEO's Desirability/Feasibility/Viability lens: basic audit logging is desirable (buyers ask for it) and feasible in 9-12 months without diverting the Composer roadmap (per Discovery & Validation Plan); full on-prem is desirable but not yet viable given the small, low-accessibility segment it unlocks relative to build cost.

**Effort and Risk for Critical Gaps**
Basic SSO/audit logging: effort M, key risk is scope creep into full compliance tooling; without it, mid-market deals stall at security review, so this cannot be skipped for a credible v1.
First-party CLI/API: effort L, key risk is legitimizing the exact bypass path (Claude Code, Codex CLI) that threatens Cursor's IDE layer; without it, the Agentic Tool Builder persona defects, but v1 can still launch and sell to the other four personas.
On-prem/regulated deployment: effort XL, key risk is multi-quarter diversion for a Low-accessibility, $2-4B segment; without it, v1 launches fine, this is a v2/v3 bet.
Model-cost margin insulation (reducing dependency on Anthropic/OpenAI pricing): effort L, key risk is no viable substitute model exists at comparable quality; without addressing it, gross margin stays structurally exposed but does not block launch.

**What Can We Cut from v1? What's Non-Negotiable?**
Non-Negotiable for v1: agentic multi-file editing (already shipped), model-agnostic routing (already shipped), basic SSO/SAML, exportable audit log of AI-authored changes. Without these, mid-market buyers won't clear security review and the deal doesn't close.
Cut from v1: full on-prem/air-gapped deployment, formal compliance certifications, dedicated first-party CLI/API product, fine-grained per-repo governance policies. These serve the smaller regulated segment and can wait for v2/v3 without blocking initial mid-market revenue.
Gray zone: how much CLI/API surface to expose in v1 (a thin read-only API may placate the Agentic Tool Builder persona without fully enabling bypass); whether to pursue a second-model relationship (e.g., open-weight models) to reduce lab dependency before or after governance ships. Both require explicit leadership judgment, not default deferral.

**Gap Analysis Table**

| Press Release Claim | Current Reality | Gap Severity | Action Required |
|---|---|---|---|
| Unified audit/logging for AI-written code | Does not exist | Critical | Build |
| Security review in "15 minutes" (SSO, governance) | No SSO/admin governance layer today | Critical | Build |
| Regulated/on-prem customers a meaningful bookings share | Zero presence in this segment | Major | Build (v2/v3) or Partner |
| Single control plane routing across model providers | Multi-model support exists; unified routing/cost-control layer does not | Minor | Build |
| No lock-in vs. single AI lab | True today (Claude + GPT support) | None | N/A |

Sources
- [IDEO Desirability/Feasibility/Viability framework](https://designthinking.ideo.com) - used to assess feasibility/viability tradeoff between basic governance (MSP) vs. full on-prem (v2/v3).
- [When Code Gets Cheap, What Comes After SaaS?](https://www.linkedin.com/pulse/when-code-gets-cheap-what-comes-after-saas-sean-o-neill-kfsve/) - moat-erosion framing applied to governance-layer urgency.
- Prior session digests (Competitive Landscape, JTBD, Future Press Release, Discovery & Validation Plan) - gap baseline; no new external research this module.
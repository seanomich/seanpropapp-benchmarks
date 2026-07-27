The Future Press Release describes Cursor as an enterprise-credible, agentic dev environment with SSO/audit parity, sustained org-wide velocity gains, and a moat that survives without proprietary model IP. Current reality (per Competitive Landscape, Positioning, JTBD digests) is a best-in-class individual-developer tool with immature enterprise governance and a thin agentic API. Applying IDEO's Desirability/Feasibility/Viability lens: desirability is proven at the IC level, feasibility of baseline enterprise trust features is Medium-High (known engineering patterns, not research risk), but viability (defensible pricing, durable moat) is unproven. The critical path is closing the SSO/audit/admin gap and shipping a priced agentic API before Microsoft's bundling or Anthropic/OpenAI's own CLIs harden around Cursor's IC beachhead.

**Minimum Sellable Product (AI-native coding environment)**
In: current agentic Tab + multi-file edit experience (proven PMF); team/org seat management; baseline enterprise trust, SSO/OIDC login, an audit log of code-affecting actions, and basic admin seat provisioning; a priced, rate-limited agentic API/CLI endpoint, even if narrow, so agentic-engineer users have a reason to route through Cursor rather than bypass it. Out: fine-grained RBAC/policy engine, on-prem/air-gapped deployment, a proprietary fine-tuned frontier model, contractual enterprise SLAs, and deep native CI/CD-specific integrations. This is the minimum a Head of DevEx could approve and a VP Eng could defend to a board, not the full platform vision.

**Effort and risk on critical gaps**
- **Enterprise SSO/audit/admin controls**: Size M. Well-understood SaaS pattern, but needs a logging pipeline and policy scaffolding Cursor hasn't shown evidence of shipping. Risk: DevEx gatekeeper blocks rollout regardless of IC enthusiasm (JTBD module). If unclosed: v1 still sells to sub-200-dev teams without formal IT sign-off, but the enterprise/Business tier ($3-5B segment, Market Sizing module) stays out of reach.
- **Priced agentic API/CLI**: Size M-L. Requires metering, abuse controls, and a pricing model for programmatic use. Risk: cedes the fastest-growing agentic-engineer segment permanently to Claude Code/Codex CLI. If unclosed: still launchable for IDE-loyal developers, but Cursor risks becoming a GUI commodity layer atop supplier APIs.
- **Validated org-wide velocity gains (60+ days)**: Size S-M. Mostly instrumentation and design-partner telemetry, not new engineering. Risk: the board/investor narrative collapses if data doesn't confirm vendor-reported multiples. If unclosed: launchable, but the entire ROI pitch (Elevator Pitch B) rests on unverified claims.
- **Durable moat independent of model access**: Size XL, long-horizon strategic bet, not a v1 build item. Risk: if Anthropic ships a comparable IDE/GUI, the "UX + trust, not model IP" thesis (Positioning module) fails outright. If unclosed: v1 still sells on today's UX lead; multi-year defensibility stays an open investment risk.

**Non-Negotiable for v1**: SSO/OIDC login, an audit log, basic admin/seat management, and some priced agentic API surface. Without these, Head of DevEx cannot approve and agentic engineers have zero reason to stay inside Cursor.

**Cut from v1**: fine-grained RBAC/policy engine, on-prem/air-gapped support, proprietary fine-tuned model, guaranteed enterprise SLA, deep CI/CD-native integrations. These are v2/v3 differentiation, not gating requirements.

**Gray zone**: how much to invest in the agentic API (thin metering wrapper vs. a real programmatic product); SOC2 baseline vs. full Type II timing; whether to actively court agentic-engineer workflows or deliberately cede that segment to preserve focus on IDE-loyal IC/enterprise buyers. These require explicit leadership judgment, not default resolution.

| Press Release Claim | Current Reality | Gap Severity | Action Required |
|---|---|---|---|
| Enterprise SSO/audit/admin parity | Immature/unverified per Positioning and Competitive modules | Critical | Build |
| Sustained org-wide velocity gains | Only IC-level, vendor-reported evidence; no telemetry | Major | Build (instrumentation + design partners) |
| Priced agentic API/CLI | Thin/informal; engineers routing to Claude Code/Codex CLI | Critical | Build |
| Durable UX/data moat independent of model | Unproven thesis; structurally dependent on Anthropic/OpenAI | Major | Partner (hedge supplier terms) + Build |
| SOC2/security certification status | Unresolved, flagged open research item in prior module | Major | Build |

**Sources**
- IDEO Desirability/Feasibility/Viability framework: https://designthinking.ideo.com
- O'Neill, "When Code Gets Cheap, What Comes After SaaS?": https://www.linkedin.com/pulse/when-code-gets-cheap-what-comes-after-saas-sean-o-neill-kfsve/ (moat/UX-vs-model-IP framing)
- Prior module outputs (Positioning, Competitive Landscape, JTBD, Market Sizing, Future Press Release) referenced throughout for gap baselines
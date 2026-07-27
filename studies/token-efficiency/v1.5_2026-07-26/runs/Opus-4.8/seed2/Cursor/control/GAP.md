**Gap Executive Summary**
The press release describes a governed, auditable, multi-agent system of record running increasingly on Cursor's own model. Cursor today is a best-in-class AI-native editor with agent mode, early enterprise controls, and a nascent Composer model. The vision gap is moderate on the editor and large on three load-bearing claims: enterprise-grade agent governance/audit, programmatic agent runtime, and Composer parity at margin-relevant scale. The critical path is the governance-and-audit layer: it is the differentiator the entire investment thesis (and the multiple) rests on, and it is the least mature.

**Minimum Sellable Product (MSP)**
The minimum product an enterprise buyer would actually pay a premium for, beyond today's editor:
In: existing AI-native editor and agent mode; team admin, SSO, privacy mode (already shipping); plus a governed agent layer that permissions which agents act on which repos, logs every agent and human change to an exportable audit trail, and enforces review-before-merge policy. SOC 2. A basic but real programmatic surface (API/MCP) so agents can be wired into CI/CD under those same controls. Composer used where it holds quality, third-party models elsewhere.
Out: full on-prem/air-gapped deployment, data-residency by jurisdiction, autonomous "fire-and-forget" engineering, Composer-only operation, and the complete "system of record" abstraction. These are v2/v3.
This MSP is credible because it answers the CISO sign-off and provable-ROI jobs (per JTBD) that a bundled assistant cannot, which is the only basis for premium pricing.

**Effort and Risk for Critical Gaps**
- Enterprise agent governance and audit (permissioning, logging, policy, exportable trail). Effort: L. Risk: building audit that satisfies real CISOs is harder than it looks; under-built, it fails procurement. Without it there is no credible v1 premium story. Non-negotiable.
- Programmatic agent runtime (API/MCP, CI/CD hooks). Effort: L. Risk: model providers (Claude Code, Codex) own this seam and ship at zero marginal cost; ship a thin surface and the agentic buyer routes around Cursor. A basic version is launchable; full parity can wait. Gray zone.
- Composer parity at scale. Effort: XL. Risk: training capital and quality parity are uncertain; if it slips, margin stays hostage to suppliers. v1 can launch on blended third-party models, so this gates margin, not launch. Cut from v1-must-have (continue in parallel).
- Data-residency / on-prem for regulated buyers. Effort: L. Risk: long, capital-heavy. Excluded from SAM already; v1 is credible without it. Cut.

**What Can We Cut from v1? What's Non-Negotiable?**
Non-Negotiable for v1: governed agent permissioning, full audit trail and export, policy/review enforcement, SSO and admin, SOC 2, a working API/MCP surface. Without the governance-plus-audit core, the buyer's only reason to pay over Copilot disappears and Cursor derates to a thin wrapper.
Cut from v1: on-prem/air-gapped, jurisdictional data-residency, fully autonomous agents, Composer-exclusive operation, and the marketed "system of record for all engineering" framing. Sell the capability, not the category, until validated.
Gray zone (decide before lock): depth of the programmatic runtime at launch (basic vs full CI/CD orchestration); how much Composer traffic to require at GA versus blended models; and whether to claim measurable ROI publicly before the Discovery pilots return signed-pilot evidence. Flag all three for the team.

**Gap Analysis Table**

| Press Release Claim | Current Reality | Severity | Action |
|---|---|---|---|
| Permissioned, logged, reversible agent actions; CISO-signed audit | Early admin/privacy controls; agent governance and audit immature | Critical | Build |
| Programmatic agent runtime into CI/CD and internal tools | Editor-anchored agent mode; limited API/MCP surface | Critical | Build |
| Runs increasingly on Cursor's own model, Composer | Composer exists; parity and inference share unverified | Major | Build |
| Privacy, SSO, audit, SOC 2 for enterprise | SSO/privacy/admin shipping; deeper compliance partial | Major | Build/Partner |
| Data-residency and on-prem for regulated environments | Flagged "team to research"; not shipping | Minor (excluded from v1 SAM) | Partner |
| Measurable cycle-time/PR gains, CFO-credible | Champion love strong; buyer-level ROI not validated at scale | Major | Build (evidence via Discovery pilots) |

**Sources**
- [IDEO Desirability/Feasibility/Viability](https://designthinking.ideo.com) - feasibility/viability framing for gap effort and risk
- [When Code Gets Cheap, What Comes After SaaS?](https://www.linkedin.com/pulse/when-code-gets-cheap-what-comes-after-saas-sean-o-neill-kfsve/) - why governance/data layer, not code generation, is the non-negotiable v1 core
- Prior modules (Future Press Release, Competitive Landscape, JTBD, Discovery Plan) - vision claims, agent-runtime maturity gaps, Composer dependency, unvalidated buyer willingness-to-pay
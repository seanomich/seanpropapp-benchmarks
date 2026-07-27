Both the audit-trail/governance layer and the headless/CI-native capability described in the Future Press Release are, per the FPR's own admission, 18-24 months out; only cross-model routing exists in usable form today, and it is not packaged as a trust feature. The gap is significant but not existential: the FPR's central claims (SOC2 same-day export, 84% first-pass PR acceptance, weekly shipping at 8-person scale) all depend on one unbuilt capability, an exportable, per-diff audit log for agent-mode changes. Everything else in the FPR is downstream of that single gap. Critical path: ship a provably reviewable agent-change log before claiming governance as a differentiator against Copilot.

**Minimum Sellable Product (MSP)**
In: Business/Enterprise tier with an agent-mode change log (who approved, what changed, which model produced it, per diff) exportable to CSV/PDF for a compliance reviewer; multi-model routing exposed as a selectable, user-facing setting rather than a hidden cost-optimization; a documented, even if limited, headless CLI/API so AI Platform Engineers have a reason to stay inside Cursor for CI rather than calling Claude Code/Codex CLI directly.
Out for v1: on-prem/air-gapped deployment, automated continuous SOC2 export, a full PR-acceptance analytics dashboard, deep headless/IDE feature parity. The MSP sells "provably reviewable AI agent changes" to a mid-market, compliance-adjacent buyer. It does not sell "regulated-enterprise-ready."

**Effort and risk for critical gaps**
1. Exportable audit log: Effort M. Risk: scope creep into a full compliance product. Without it, there is no credible governance story versus Copilot; this blocks launch.
2. On-prem/air-gapped: Effort XL. Risk: multi-year distraction chasing the lowest-fit segment (2/5 ICP). Can launch v1 without it; simply excludes regulated enterprise.
3. Headless/CI-native execution + documented API: Effort L. Risk: AI Platform Engineers are already routed to model-native CLIs; a minimal documented API is closer to non-negotiable than optional, since losing this persona validates the "supplier becomes competitor" thesis.
4. Cross-model routing as a user-facing trust feature: Effort S-M. Risk: model quality convergence erodes the differentiator inside the FPR's own horizon. Can launch v1 with routing framed as a reliability/cost hedge rather than a governance pillar.
5. Validated PR-acceptance/reverted-diff metrics: Effort S. Risk: current figures (61%→84%, -50% reverted diffs) are illustrative, not measured. Quoting them externally before real telemetry exists is a reputational risk if a technical buyer challenges the number.

**Non-negotiable, cut, and gray zone**
Non-negotiable for v1: exportable per-diff audit log; a documented (even minimal) headless/API surface; real usage telemetry before any external metric is quoted.
Cut from v1: on-prem/air-gapped deployment; a standalone compliance-dashboard product; full CI/IDE feature parity with model-native CLIs.
Gray zone: cross-model routing marketed as a "governance" feature. Applying IDEO's Desirability/Feasibility/Viability lens, it is desirable (buyers like optionality) and feasible (technically live today), but viability is unproven, there is no evidence buyers will pay a premium for routing specifically versus treating it as table stakes. Do not build a headline claim around it until Discovery Plan assumption #2 (willingness to pay a premium over bundled Copilot) is tested.

| Press Release Claim | Current Reality | Gap Severity | Action Required |
|---|---|---|---|
| Exportable audit trail, same-day SOC2 export | No audit log exists; agent changes not systematically logged | Critical | Build |
| Headless/CI-native execution, documented API | Thin/undocumented API; AI Platform Engineers use Claude Code/Codex CLI instead | Critical | Build (minimal) |
| On-prem/air-gapped parity | Not available | Major | Partner/Defer |
| 61%→84% PR acceptance, -50% reverted diffs | Illustrative figures, no measured telemetry | Major | Build (instrumentation) |
| Cross-model routing as governance differentiator | Routing exists technically; not marketed or proven as a paid feature | Minor | Validate before Build |

Sources
- IDEO Desirability/Feasibility/Viability: https://designthinking.ideo.com - used to frame the gray-zone judgment on cross-model routing as a marketed feature.
- Build vs Buy: https://www.linkedin.com/pulse/build-vs-buy-make-beer-taste-better-sean-o-neill/ - informed the Build/Buy/Partner framing in the gap table, particularly the on-prem/air-gapped deferral.
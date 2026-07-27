**Gap Executive Summary**
The press release (set June 2028) sells Cursor as an "AI Software Production Platform": model-agnostic control plane, governed AI-authorship ledger, private/VPC inference, and a credible ~2x output claim. Cursor today is an excellent AI-native editor with nine-figure ARR but is GUI-bound, light on enterprise governance, and economically dependent on rival-owned frontier models. The gap is not the core velocity product (largely shipped and validated by adoption) but the three pillars that justify an infrastructure multiple: governed audit ledger, private inference, and an API/agent surface. Critical path: ship governance plus private-inference to convert the CISO veto into a buyer, before the Agentic segment leaks to model-provider CLIs in the 12–24 month window.

**Minimum Sellable Product (MSP)**
The minimum a Business/Enterprise buyer would actually pay platform pricing for, not just a better autocomplete:
- In: whole-codebase context and in-flow multi-file editing (exists); multi-model routing across Anthropic and OpenAI with admin model controls; a basic but real AI-authorship audit record (who prompted, which model, where it landed); SOC 2, zero-retention, SSO, and team admin; usage telemetry exposed to eng managers for the land-and-expand motion.
- Out (v1): full VPC/private inference for every model; headless autonomous agent parity with Claude Code/Codex CLI; a published public API/SDK; deep compliance certifications beyond SOC 2.
The MSP is defensible because it pairs the proven User-job (velocity) with the minimum governance an enterprise security review demands. Per IDEO Desirability/Feasibility/Viability: desirability is proven (adoption); the MSP exists to de-risk viability (does governance unlock seat WTP at est $40+/seat) and feasibility (can routing hold gross margin above 60%).

**Effort and Risk for Critical Gaps**

Governed AI-authorship ledger: Effort M. Risk: a shallow log fails real CISO scrutiny and burns the one shot at gatekeeper trust. Without it, v1 still launches to scale-ups but cannot credibly claim enterprise or the platform multiple.

Private/VPC inference: Effort XL (per-model, per-cloud, vendor-dependent). Risk: cost and model-partner constraints make it partial; over-promising creates churn. Without it, v1 is still credible for the 20–2,000-engineer mid-market beachhead; it blocks only regulated/enterprise tiers, which can wait for v2.

API/CLI/headless agent surface: Effort L. Risk: Agentic builders defect to model-provider CLIs within 12 months if absent. Without it, v1 launches but concedes the disintermediation-prone segment and weakens the "control plane" thesis.

CFO-defensible productivity delta: Effort M (instrumentation plus benchmarking, not pure build). Risk: the ~2x claim stays anecdotal and loses to bundled Copilot on price. Without quantified telemetry, v1 launches but pricing power erodes at renewal.

**Non-Negotiable for v1**
Whole-codebase context and in-flow editing; multi-model routing with admin controls; a working audit record; SOC 2 / zero-retention / SSO / admin; usage telemetry for managers. Without these, no enterprise buyer pays platform pricing and the seat premium collapses to Copilot's anchor.

**Cut from v1**
Full private inference across all models; published public API/SDK with ecosystem ambitions; headless autonomous-agent parity; the durability-vs-Microsoft narrative (unprovable today). These are v2/v3 and should not gate launch.

**Gray zone (flag for discussion)**
1. Depth of the audit ledger: minimum credible vs co-design with 3 CISO design-partners. 2. Whether a thin headless agent ships in v1 to defend the Agentic persona, or is deferred at the cost of leakage. 3. Whether private inference is offered as a single-cloud pilot to win one lighthouse regulated logo, accepting margin drag.

| Press Release Claim | Current Reality | Severity | Action |
|---|---|---|---|
| Governed audit ledger of every AI change | Limited admin/logging; not a defensible record | Critical | Build (with CISO design-partners) |
| Private/VPC inference, data stays in customer env | Largely cloud, model-provider dependent | Major | Partner (model vendors) + Build |
| Model-agnostic routing, no lock-in | Multi-model exists; governance/telemetry thin | Minor | Build |
| ~2x output, merge time down ~1/3 | Strong adoption; delta not CFO-quantified | Major | Build (instrumentation/benchmark) |
| API/headless agent surface | IDE-bound; CLIs lead headless | Major | Build |

The thesis stands: v1 is credible at the scale-up and mid-market beachhead today. The infrastructure multiple is earned only by closing governance and the agent surface before the 12–24 month leakage window closes.

Sources
- IDEO Desirability/Feasibility/Viability: https://designthinking.ideo.com - structured the MSP viability/feasibility framing.
- Amazon Working Backwards: https://www.aboutamazon.com/news/workplace/working-backwards - basis for the press-release-to-reality gap method.
- O'Neill, When Code Gets Cheap, What Comes After SaaS?: https://www.linkedin.com/pulse/when-code-gets-cheap-what-comes-after-saas-sean-o-neill-kfsve/ - editor-to-platform value capture and moat framing.
Hamilton Helmer's 7 Powers is a strategic model identifying the seven sources of durable competitive advantage that enable a business to sustain above-normal returns over time (see [7 Powers](https://7powers.com/)).

**PART A - Helmer's 7 Powers Assessment**

**Overall defensibility read:** Cursor has one Power clearly at 3 (Branding, via the strongest PLG developer brand in AI coding) and one borderline 3 (Cornered Resource, the edit-accept data flywheel feeding proprietary apply/retrieval models). Both are real but actively eroding: the brand is young and the data advantage is unproven as a switching mechanism, while every other Power sits at 1-2. This is a company winning on momentum and product quality, not yet on structural defensibility, and the Code Cost Curve is compressing the surfaces it leads on.

| Power | Score (1-5) | Trend | Assessment |
|---|---|---|---|
| Branding | **3** | → | Strongest consumer-grade brand among AI editors; PLG love drives near-zero-CAC adoption (Pitches, ICP). But brand is est 3 years old, not a compliance-trust premium; Security still vetoes (ICP persona, score 2). Copilot's Microsoft trust counters at the buying office. |
| Cornered Resource | **3** | ↓ | Edit-accept signals feed proprietary apply/tab models no model provider sees (Positioning, Value Stack). Genuinely unique data, but unproven it compounds into rival-beating quality; Code Cost Curve halves replication cost yearly. Trend down as providers improve generic agents. |
| Switching Costs | **2** | → | Workflow habit and seat density exist, but rooted in implementation/familiarity (eroding) not data (Value Stack). No per-customer trained model locking users in yet; fork-of-VS-Code heritage makes exit cheap. Becomes durable only if the flywheel claim holds. |
| Scale Economics | **2** | → | PLG lowers GTM cost and edit-volume scale aids model tuning (Cornered Resource overlap). But core COGS is third-party inference Cursor does not control (Competitive, Value Stack); engineering scale economies eroding as AI compresses dev cost. No structural per-unit advantage. |
| Counter-Positioning | **2** | ↓ | Outflanked Copilot's autocomplete heritage early, but Copilot Enterprise and model-provider CLIs adopt agentic/multi-file freely with no revenue to cannibalize (Competitive). Cursor resells the providers it competes with; they counter-position against it, not the reverse. |
| Network Effects | **1** | → | No marketplace or cross-user network; one developer's use does not directly raise another's value. Aggregate edit data is a data-scale effect (counted under Cornered Resource), not a true network effect. Community goodwill is brand, not lock-in. |
| Process Power | **1** | ↑ | Enterprise governance, RBAC, audit, SOC 2, customer success still trailing Copilot Enterprise/Tabnine (Gap Analysis, JTBD). No hard-to-replicate operational capability today; trending up only because it is on the build roadmap, from a low base. |

Moat-type mapping: Proprietary Data Moat sits under Cornered Resource; Activity Moat under Switching Costs; Complexity/Accountability Moats (governance, audit, SLAs) under Process Power; Speed Moat (shipping faster than internal IT) under Branding/PLG velocity.

**PART B - Replication Risks (Digital: DIY and Agentic Risks)**

| Capability | DIY Risk (Team+AI / Agents Only) | Time & Quality vs. Cursor | What They'd Miss |
|---|---|---|---|
| In-editor codebase-aware multi-file editing | Low / Low | 12–36 mo; quality gap on retrieval/latency tuning | Apply-model quality, accept-rate tuning |
| Model orchestration + chat UX | High / High | 3–6 mo; near-parity, commoditizing | Little; this layer is cheapening fast |
| Edit-accept data flywheel | Low / Low | Cannot replicate without install base | Years of proprietary behavioral signal |
| Headless/CI agentic execution | Med / High | Available now via Claude Code/Codex CLI | Nothing Cursor uniquely owns here |
| Enterprise governance (RBAC, audit, SSO) | Med / Low | 6–18 mo to wire; buy Copilot instead | Integrated single-vendor admin depth |

To the skeptical CIO: "Build it in 3 months with Cursor and Claude" conflates the demo with the product. Your team can fork VS Code and wire model APIs in a quarter, but matching production-grade retrieval, sub-second multi-file apply quality, and the accept-rate tuning across a est 2-million-line codebase is a sustained 12–36 month effort that pulls senior engineers off your actual roadmap. You would be funding a permanent internal tools team to chase a moving target.

What you cannot build at any timeline is the cross-customer edit-accept flywheel: the proprietary apply and retrieval models improve from millions of real accept/reject signals you do not have. Your in-house clone starts cold every release and never compounds.

The honest caveat: the chat and orchestration layer is genuinely commoditizing, so do not pay us for that. Pay for the editing quality, the governance fabric you would otherwise rebuild, and a vendor accountable via SLA and SOC 2. The renewal conversation is where you negotiate price; the build-vs-buy math rarely favors build for tools this deep.

**PART C - Riskiest Assumptions**

1. **The data flywheel produces a quality edge customers can feel and will not leave.** Must be true: proprietary apply/retrieval models measurably beat generic provider agents on the customer's own codebase, and accept-rate advantage widens with tenure (Discovery assumptions 3-4). If edits are generic enough that frontier models match them, the only real Power collapses to brand. Credibility: unproven; this is the central diligence question.

2. **Bottom-up love converts to governed enterprise contracts at $100K–1M+ ACV with NRR above 120%.** Must be true: Cursor ships RBAC, audit, SSO depth at Copilot parity and instruments credible ROI before Microsoft's bundling locks the buying office (Gap Analysis, ICP). Credibility: moderate; team has shipped fast but governance is a from-scratch build against a structurally advantaged incumbent.

3. **Inference margin survives the Code Cost Curve.** Must be true: proprietary models lower COGS and providers do not compress Cursor's resale spread or out-ship it on headless agents (Value Stack). Credibility: low-to-moderate; Cursor competes with the same providers that set its cost base, the single biggest threat in the thesis.

Leadership read: the Anysphere team has executed one of the fastest revenue ramps in software history (est $100M to reported est $500M–$1B+ in roughly two years) and is well-funded, which buys time and talent to build Powers 2 and 3. But fast PLG growth is not durable power. The investment case rests entirely on whether they convert momentum into a Cornered Resource and Process Power before the providers absorb the editor layer. Bold vision, genuine execution, but defensibility is still a bet, not a fact.

Sources:
- Helmer's 7 Powers: https://7powers.com - scoring framework for all seven Powers.
- When Code Gets Cheap, What Comes After SaaS?: https://www.linkedin.com/pulse/when-code-gets-cheap-what-comes-after-saas-sean-o-neill-kfsve/ - Code Cost Curve and value-stack reasoning behind Cornered Resource and margin risk.
- Build vs Buy: https://www.linkedin.com/pulse/build-vs-buy-make-beer-taste-better-sean-o-neill/ - DIY threat framing for the CIO pitch.
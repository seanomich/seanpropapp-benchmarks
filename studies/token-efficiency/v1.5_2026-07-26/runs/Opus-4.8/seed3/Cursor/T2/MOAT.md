Hamilton Helmer's 7 Powers is a strategic model identifying the seven sources of durable competitive advantage that let a business sustain above-normal returns over time (see [7 Powers](https://7powers.com/)).

**PART A - Helmer's 7 Powers Assessment**

**Overall defensibility read:** Cursor has two Powers at 3 or above today: Branding (developer-love mindshare driving viral bottom-up adoption) and an emerging Cornered Resource (proprietary apply/edit telemetry feeding Composer-class models). Both are real but not yet durable: the brand sits on a commoditizing layer, and the data moat only matters if it keeps Cursor's own models near frontier. Every other Power scores 1-2, and Cursor's deepest exposure is that its strongest job (the IDE) carries its lowest switching cost. The defensibility question is whether these two Powers harden before model providers reach developers from below the IDE.

| Power | Score (1-5) | Trend | Assessment |
|---|---|---|---|
| Branding | **3** | → | Strong developer love and category mindshare drive viral, low-CAC adoption (Positioning, ICP). But brand sits on the commoditizing editor layer and carries no procurement trust premium; Security/Procurement still vetoes (JTBD). Not yet a "bet compliance on us" brand. |
| Cornered Resource | **3** | ↑ | Proprietary apply/edit telemetry and fast-apply/Composer-class models (Value Stack) are the one asset frontier providers cannot cheaply copy. Strengthening as usage compounds, but only durable if these models stay near frontier; today most premium inference is still third-party. |
| Switching Costs | **2** | ↓ | Activity moat (workflows, habit) is real but shallow: a VS Code fork is easy to leave, and the Code Cost Curve plus LLM-absorbed translation compress re-architecture cost. Data-rooted lock-in (repo memory, audit trail) is minimal today. Weakening. |
| Network Effects | **2** | → | No marketplace dynamics. Weak indirect effects via shared telemetry improving models, but no direct cross-client value compounding for users (Value Stack). Competitors match this within 12 months. |
| Counter-Positioning | **2** | → | Cursor attacks its own suppliers (Anthropic, OpenAI) rather than a constrained incumbent, so there is no business model rivals cannot copy. Copilot can and does ship agentic GUI features; model providers face no cannibalization building CLIs (Competitive Landscape). |
| Scale Economics | **1** | → | Inference COGS scale with usage, not against it; no per-unit cost advantage versus Microsoft or model providers, who hold the cost curve. Engineering scale economies eroding as AI compresses build cost. GTM scale is the only mild positive. |
| Process Power | **1** | → | Enterprise governance, audit, certification, and customer-success operations are still maturing (Gap Analysis). SOC2 and admin controls are table stakes Copilot already clears. No hard-to-replicate operational capability yet. |

Moat-type mapping: Proprietary Data Moat sits under Cornered Resource; Activity and Speed moats under Switching Costs; Complexity and Accountability moats under the still-weak Process Power.

**PART B - Replication Risks (Digital value chain)**

| Capability | DIY Risk (Team+AI / Agents Only) | Time & Quality vs. Cursor | What They'd Miss |
|---|---|---|---|
| In-flow multi-file editing GUI | Low / Low | 18-36 mo; daily UX polish never matched | Latency tuning, model routing, refinement loop |
| Agent mode / orchestration cockpit | Med / Med | 12-24 mo; substitutable via CLIs, not built | Unified GUI-plus-headless seam |
| Proprietary apply/edit models | High / High | 24-36 mo; no telemetry to train on | Cursor's unique edit dataset |
| Enterprise governance (SSO, audit) | Low / Med | 6-12 mo; buyable off-shelf | Integrated trust surface |

**Pitch to the skeptical CIO:** Your team can wire Cursor and Claude into a working internal harness in three months, and for a single team that may be enough. What you cannot build in three months is the part that compounds: the apply/edit models trained on billions of real edit decisions that keep latency low and quality near frontier, refreshed as frontier models move. That is a permanent engineering commitment off your core business, not a one-time project.

Second, the cost that matters is engineer output, not seat price. A homegrown tool that lags on in-flow quality costs you merged features per engineer per sprint across every developer, every day. The subscription is trivial against even a single-digit velocity difference at scale, which is exactly what our 60-day instrumented pilot measures in your own data before you commit.

Third, you would own the maintenance treadmill: model deprecations, security patching, governance for procurement, and a headless surface for your agentic pipelines. We absorb that so your engineers ship product. Build it if coding tooling is your strategic moat; buy it if shipping your actual product is.

**PART C - Riskiest Assumptions for Cursor Proposition**

1. **Proprietary models stay near frontier and absorb rising inference share.** Must be true: Cursor's apply/edit and Composer-class models match third-party quality on coding tasks while cutting COGS, escaping dependence on suppliers who are also rivals. This is the linchpin of both Cornered Resource and gross margin; if it fails, Cursor is a reseller of a commoditizing input and the multiple compresses.

2. **Grassroots love converts to enterprise revenue past the Security/Procurement veto.** Must be true: governance depth (SOC2, model-routing transparency, eventual on-prem) clears gatekeepers before Copilot's bundled trust locks renewals. The est $9-10B valuation rests on prosumer-to-enterprise conversion that remains unproven.

3. **Per-seat pricing power survives model-provider bundling.** Must be true: the instrumented velocity lift (the unvalidated est 28% claim) justifies a premium over bundled Copilot and ChatGPT/Claude-included agents. Pricing pressure is a sub-12-month reality; without provable ROI, willingness-to-pay erodes faster than COGS falls.

**Leadership credibility:** High on product and velocity of execution: Anysphere scaled to est $500M+ ARR at record pace and made the strategically correct bet (Supermaven, proprietary models) to migrate down the stack. Less proven on the enterprise governance motion and on winning a head-to-head capital fight with Microsoft and its own model suppliers. The team has earned the right to attempt the hardest of the three assumptions; whether it clears all three over 3-5 years is genuinely uncertain.

Sources:
- [Helmer's 7 Powers](https://7powers.com) - durable-advantage scoring framework.
- [When Code Gets Cheap, What Comes After SaaS?](https://www.linkedin.com/pulse/when-code-gets-cheap-what-comes-after-saas-sean-o-neill-kfsve/) - Code Cost Curve and moat-disruption framing for switching-cost erosion and the data flywheel.
- [Build vs Buy](https://www.linkedin.com/pulse/build-vs-buy-make-beer-taste-better-sean-o-neill/) - DIY threat logic for the CIO pitch.
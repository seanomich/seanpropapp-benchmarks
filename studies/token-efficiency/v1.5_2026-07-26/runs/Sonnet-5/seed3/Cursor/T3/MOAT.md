Hamilton Helmer's 7 Powers framework identifies seven distinct sources of durable competitive advantage, benefits that compound over time and allow a business to sustain returns above its cost of capital, rather than seeing them competed away (see [7 Powers](https://7powers.com)).

**Overall defensibility read:** Cursor currently has one Power scoring at 3 or above: Branding, rooted in genuine developer affinity and trust built through product quality (Priya Raman and Sam Whitfield quotes, Customer Quotes module). Every other Power scores 1-2, meaning Cursor has no structural cost, network, resource, or process advantage that a well-funded competitor could not replicate within 12-24 months. One Power at 3 can sustain above-normal returns if it deepens and compounds, but a Branding-only moat is unusually exposed to price competition (Value Stack: DIY/OSS pricing pressure already live) and is trending down, not up.

| Power | Score (1-5) | Trend | Assessment |
|---|---|---|---|
| Branding | **3** | ↓ | Genuine developer trust/affinity (Staff Eng Fit=5, Prosumer retention quote). Activity/Complexity moat is thin: no compliance trust premium (Compliance Fit=2). Eroding as free Copilot and OSS agents close the quality gap (Code Cost Curve, Value Stack). |
| Counter-Positioning | **2** | ↑ | Model-agnosticism is a real structural asymmetry, Copilot can't abandon Azure/OpenAI ties and Claude Code can't abandon Anthropic without cannibalizing parent revenue. But Cursor hasn't monetized this (10x Alternative pricing unshipped), so it's latent, not realized. |
| Switching Costs | **2** | ↓ | Activity moat exists (custom rules, context config) but VS Code fork architecture keeps technical lock-in low by design (IDE-agnostic is the pitch). Platform Lead flagged "migration-effort cost" as real but modest. Code Cost Curve compresses this further as rearchitecture gets cheaper. |
| Scale Economics | **1** | → | No evidence per-unit cost falls with scale beyond standard API volume discounts available to any customer of OpenAI/Anthropic. Model COGS is a pass-through, not a proprietary cost curve. |
| Network Effects | **1** | → | No cross-client data flywheel, marketplace, or community effect evidenced. Context engine could theoretically compound with usage data, but no proprietary training or benchmark asset is confirmed. |
| Cornered Resource | **1** | → | No proprietary/fine-tuned model, no exclusive data, no regulatory license, no exclusive partnership. Explicitly "not a foundation-model company" per Positioning Statement's "What Are We Not." |
| Process Power | **1** | ↑ | Accountability/Complexity moat absent today: no SOC 2 Type II, data residency, IP indemnification, SSO/audit (Gap Analysis). Trending up only because these are the explicit MSP build priority for the next 12-18 months, not because anything exists now. |

**Part B: DIY and Agentic Replication Risk (Digital value chain)**

| Capability | DIY Risk (Team+AI / Agents Only) | Time & Quality vs. Cursor | What They'd Miss |
|---|---|---|---|
| Single-file autocomplete/chat | High / High | Weeks; near-parity via Continue, Cline, raw APIs | Little; this layer is already commoditizing (Value Stack) |
| Multi-file/cross-repo agent orchestration | Medium / Medium-High | 3-6 months; lower reliability than Cursor's tuned context engine | Cross-repo edge-case handling, tested at scale across many codebases |
| IDE integration and iteration velocity | Low / Low | 6-12 months to match shipping cadence and UX polish | Cursor's release speed and accumulated product refinement |
| Enterprise trust layer (SSO, audit, compliance) | N/A, this is Cursor's own gap, not a customer DIY option | 12-18 months for Cursor itself | Not a DIY risk; a self-inflicted feasibility gap (Gap Analysis) |

Your team could build a competent multi-file agent in three months, and Claude Code plus a Cursor-like harness gets you most of the raw capability. What you won't build in three months is the tuned cross-repo context engine that took Cursor two-plus years of production usage data and edge-case hardening to refine, or the release cadence that keeps pace with monthly model upgrades. Three months buys you a working prototype; it doesn't buy you the reliability curve enterprise engineering teams need before they trust agent-authored PRs in production.

The honest counter is that this gap is narrowing, not widening. The Code Cost Curve (Value Stack) means the capability you'd need six months to build today, you'll need three months to build next year. If your engineering org has 5-15 strong engineers and a mandate, in-house tooling is a credible medium-term substitute for the coding-assistant layer specifically, which is why Cursor's own defensibility case cannot rest on this layer alone.

Where the subscription earns its keep is everything DIY doesn't touch: you're not paying for autocomplete, you're paying to avoid becoming a part-time AI-tooling vendor to your own engineering org, maintaining context-engine tuning, model-routing logic, and IDE integration work as every underlying model changes monthly. That said, this pitch is honest only if Cursor ships the enterprise trust layer; today, procurement risk (not engineering capability) is the stronger reason a CIO delays, since Copilot Enterprise is already the bundled default (Value Stack, ICP module).

**Part C: Riskiest Assumptions**

1. **Enterprise trust layer ships before the next Copilot Enterprise renewal cycle forces a bake-off.** Must be true: SOC 2 Type II roadmap, data residency, IP indemnification, and SSO/audit ship within 12-18 months (Gap Analysis) while enterprise buyers wait rather than default-renew Copilot. Credibility: unproven; no compliance function evidenced yet, and this capability is orthogonal to Anysphere's demonstrated strength (product iteration speed, not enterprise trust-building or regulated-industry sales motion).

2. **The context/orchestration moat compounds faster than commoditization.** Must be true: proprietary cross-repo context assets deepen with usage faster than OSS agents (Cline, Continue) and Claude Code close the capability gap. Credibility: plausible given current Fit=5 with Staff Engineers, but unverified without proprietary data or model assets to anchor it structurally (Cornered Resource score of 1).

3. **Model providers keep API access open rather than vertically integrating the IDE.** Must be true: OpenAI and Anthropic continue selling access rather than absorbing the orchestration layer natively, a 12-24 month risk flagged across the Competitive Landscape and Value Stack modules. Credibility: entirely outside Cursor's control; this is the single assumption most capable of invalidating the entire business model regardless of execution quality.

Anysphere's team has proven it can out-iterate incumbents on product; it has not yet proven it can win the enterprise trust, data-moat, or platform-dependency battles that determine whether this is a durable business or a fast-depreciating feature. That gap, not product quality, is the defensibility question for this proposition.

**Sources**
- Helmer's 7 Powers: https://7powers.com - framework and scoring calibration
- Sean O'Neill, When Code Gets Cheap, What Comes After SaaS?: https://www.linkedin.com/pulse/when-code-gets-cheap-what-comes-after-saas-sean-o-neill-kfsve/ - Code Cost Curve framing applied to switching-cost and moat trend analysis
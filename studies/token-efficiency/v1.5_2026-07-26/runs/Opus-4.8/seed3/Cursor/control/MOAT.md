Hamilton Helmer's 7 Powers is a strategic model identifying the seven sources of durable competitive advantage that let a business sustain above-normal returns over time (see [7 Powers](https://7powers.com/)).

**PART A - Helmer's 7 Powers Assessment**

**Overall defensibility read:** Cursor has three Powers at 3 or above today: Branding (developer love and bottom-up pull, validated by est $500M+ ARR with near-zero CAC), Switching Costs (codebase-context embedding and workflow lock-in at the user layer), and Counter-Positioning (model-neutral routing that neither Microsoft nor the labs can adopt without cannibalizing their core economics). None reaches 4. All three are real but shallow, and two are actively pressured by the Code Cost Curve. The honest investor verdict: Cursor is defensible enough to sustain above-normal returns for now, but its strongest Powers sit at the layer most exposed to commoditization, so durability depends entirely on the 24-month migration to a proprietary context-and-governance moat.

| Power | Score (1-5) | Trend | Assessment |
|---|---|---|---|
| Branding | **3** | ↑ | Genuine developer trust premium drives viral bottom-up adoption (Elevator Pitch, ICP). Engineers actively pull Cursor over the Copilot default. But brand love is not yet "bet your compliance on it" CISO trust; enterprise governance brand still maturing. |
| Switching Costs | **3** | → | Codebase-context indexing, learned workflows, and multi-file edit habits embed Cursor in daily work (JTBD, Value Stack). Data-rooted, so partly durable; but rearchitecture is cheaper as code costs fall, and seat-level switching to a CLI is low-friction for power users. |
| Counter-Positioning | **3** | → | Model-neutral routing is a structural bind for rivals: Microsoft is locked to OpenAI/Azure economics, labs cannot be neutral (Competitive Landscape). Incumbents would cannibalize core revenue to match. Real, but neutrality erodes if one lab pulls decisively ahead. |
| Scale Economics | **2** | → | Cross-repo data improves retrieval (a real edge) and GTM is viral, but core generation is rented from labs, so the largest cost scales against Cursor, not for it. Engineering scale economies eroding per Code Cost Curve. |
| Cornered Resource | **2** | ↑ | Supermaven talent and early owned models (Composer) are assets, not yet exclusive or scarce enough to corner. No regulatory license or unique dataset competitors cannot access. Trend up as owned-model capacity grows. |
| Network Effects | **2** | → | Weak. Some community and aggregate usage-data benefit, but value does not materially compound per additional customer. No marketplace or cross-client lock-in comparable to true network businesses. |
| Process Power | **1** | ↑ | Minimal. Enterprise governance, audit, and customer-success capabilities are nascent versus Copilot's procurement-grade operations (Gap Analysis). Replicable today; building, not built. |

The Proprietary Data Moat and Activity Moat both map to Switching Costs; the Speed Moat (shipping ahead of internal IT) reinforces Branding; the Complexity and Accountability Moats (compliance, SLAs, audit) map to Process Power, where Cursor is weakest.

**PART B - Replication Risks (Digital: DIY & Agentic)**

| Capability | DIY Risk (Team+AI / Agents Only) | Time & Quality vs. Cursor | What They'd Miss |
|---|---|---|---|
| Codebase-aware retrieval/indexing | Low / Low | 12-36 mo; quality lag persists | Tuning across millions of repos; reliable multi-file edits |
| Raw generation/completion | High / High | Now; parity (same models) | Nothing; this is rented and commoditized |
| Sub-second edit-apply UX | Med / Low | 12-24 mo; usually inferior | Latency engineering, fit-and-finish |
| Multi-model routing + spend control | Med / Med | 6-18 mo; partial | Cost optimization, governance plumbing |
| Enterprise governance (SSO, privacy, audit) | Med / Low | 12-24 mo; thin | Procurement-grade controls, data-residency |

**Pitch to the skeptical CIO:** Your team can absolutely wire Claude into an internal wrapper in three months. What they cannot do in three months is match the retrieval quality tuned across millions of repositories, the sub-second edit-apply that makes engineers actually use it, or the spend governance that stops your usage-based model bill from tripling unnoticed. You will have built a chat assistant, not a coding environment, and you will own its maintenance forever against a team whose entire company is improving it weekly.

The real cost is not the build; it is the opportunity cost of your best engineers maintaining undifferentiated plumbing instead of shipping your product, and the margin leak when raw API calls run uncapped in CI. At est $40 per seat, the build-versus-buy math only favors building if coding tooling is your strategic moat, and it is not.

Where you are right: raw generation is commoditizing, and pricing pressure on renewals is a real 12-month risk as the labs bundle agents. So negotiate hard on price, but buy the context, routing, and governance layers, because those are the parts that take years, not months, and the parts that protect you from the very vendor lock-in you would otherwise be building toward.

**PART C - Riskiest Assumptions**

**1. Bottom-up prosumer love converts to governed enterprise contracts at a premium over Copilot's procurement default.** Must be true: net revenue retention compounds, CISO/procurement gates clear, and buyers fund a second line item. Credibility: moderate. The viral motion and product lead are proven; enterprise conversion is the unvalidated number on which the entire re-rating rests (Market Sizing, Discovery Plan).

**2. Defensibility migrates off rented tokens onto a proprietary context-and-governance layer before the labs lock in the agentic workflow.** Must be true: the codebase-context graph becomes demonstrably proprietary, owned models anchor margin, and a governed CLI ships ahead of Claude Code/Codex. Credibility: moderate-to-low. The Supermaven acquisition and Composer show intent and execution speed, but the labs control the layer Cursor depends on and compete directly.

**3. Spend-per-developer holds as generation trends toward bundled-free.** Must be true: governance and context command premium pricing even when raw generation is near-zero. Credibility: the structural risk. If this fails, demand flows through Cursor to labs and clouds while Cursor competes on interchangeable UX (Value Stack, Jevons).

Leadership credibility overall is high on product velocity and capital-raising, unproven on enterprise GTM and margin discipline. The team has earned the benefit of the doubt on execution; the open question is structural, not managerial.

Sources:
- [Helmer's 7 Powers](https://7powers.com) - framework and scoring calibration across all seven Powers
- [When Code Gets Cheap, What Comes After SaaS? (Sean O'Neill)](https://www.linkedin.com/pulse/when-code-gets-cheap-what-comes-after-saas-sean-o-neill-kfsve/) - Code Cost Curve and moat-migration basis for trend scoring and Part C
- [Build vs Buy (Sean O'Neill)](https://www.linkedin.com/pulse/build-vs-buy-make-beer-taste-better-sean-o-neill/) - DIY assessment in Part B and the CIO pitch
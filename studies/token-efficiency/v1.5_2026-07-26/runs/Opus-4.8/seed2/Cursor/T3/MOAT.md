Hamilton Helmer's 7 Powers framework is a strategic model identifying the seven sources of durable competitive advantage that let a business sustain above-normal returns over time (see [7 Powers](https://7powers.com/)).

**PART A - Helmer's 7 Powers Assessment**

**Overall defensibility read:** Cursor has two Powers at 3 or above today: Branding (revealed developer preference, proven by engineers expensing it personally) and a borderline Switching Cost (codebase indexing plus emerging org governance). Both are real but contested, and neither is yet supplier-proof. Every structurally stronger Power (Scale, Network Effects, Cornered Resource) sits at 1-2 because the value chain commoditizes and the frontier model is rented, not owned. The durability question hinges entirely on whether Composer economics and governance lock-in convert that brand into switching cost before model owners disintermediate the editing layer.

| Power | Score (1-5) | Trend | Assessment |
|---|---|---|---|
| Branding | **3** | → | Revealed preference moat: engineers expense Cursor personally (JTBD), strongest B2B desirability signal. But trust premium weak in regulated buys ("bet your compliance on this?"); consumer-grade brand, not yet enterprise-grade. Per Positioning, this is the single hardest-to-fake asset. |
| Switching Costs | **3** | ↑ | Codebase indexing/retrieval and workflow embedding create activity-moat stickiness; org governance (SSO/SCIM/audit) deepens lock-in once shipped (Gap Analysis). Data-rooted (durable); implementation lock eroding as AI cheapens rearchitecture. Trend up only if governance lands. |
| Counter-Positioning | **2** | → | Wedge against Copilot's bundled-incumbent model (Positioning) is real but imitable: Microsoft can ship agentic UX without cannibalizing seats. Against model suppliers there is no counter-position; they sit upstream. Early indicator, not structural. |
| Process Power | **2** | ↑ | Fastest-shipping team (Cursor 2.0, Composer) suggests an execution edge, but no proven operational capability (compliance, customer success at scale) competitors cannot replicate. Speed moat real now, not durable. Rising as enterprise muscle builds. |
| Scale Economics | **1** | → | No structural cost advantage: inference is rented from Anthropic/OpenAI, so per-unit cost scales with usage, not down. Composer aims to fix this but unproven. Engineering scale economies eroding industry-wide (Value Stack). GTM scale modest. |
| Network Effects | **1** | → | Largely absent. No marketplace or cross-client data effect that makes the product better as more buy. Community/habit exists but is brand, not network. Proprietary cross-org workflow data could create one later; not present today. |
| Cornered Resource | **1** | → | Controls no exclusive resource: models are licensed, no regulatory licenses, no proprietary dataset rivals cannot access. Codebase data is per-customer, not cornered. Composer talent is the closest thing, and it is contestable. |

Proprietary Data Moat → Switching Costs (codebase index) and a future Network Effect (cross-org data). Activity Moat → Switching Costs. Complexity/Accountability Moats (compliance, DPA, SLAs) → Process Power once shipped. Speed Moat → Process Power (currently transient).

**PART B - Replication Risks (Digital: DIY and Agentic)**

| Capability | DIY Risk (Team+AI / Agents Only) | Time & Quality vs. Cursor | What They'd Miss |
|---|---|---|---|
| Core multi-file editing/completion | Low / Med | 6-12mo, inferior polish/latency | Indexing depth, UX refinement, model tuning |
| Codebase indexing/retrieval | Med / Low | 12-18mo, hard to match at scale | Years of retrieval optimization |
| Enterprise governance (SSO/SCIM/audit) | Med / Low | 9-15mo, buildable but costly | Certified compliance, signed DPA, vendor accountability |
| Agentic orchestration (headless/MCP) | Med / High | Agents-only route to Claude Code/Codex direct | Nothing; suppliers serve this natively, Cursor weakest here |
| Owned-model economics (Composer) | High / High | 24-36mo, capital/talent-prohibitive | Frontier model, margin protection |

The real DIY threat is not a prospect rebuilding Cursor; it is a prospect routing agentic work straight to the model owner and skipping the IDE layer entirely (Competitive Landscape).

To the skeptical CIO: Your team can clone the editing surface in three months, and you should, if editing is all you want; that layer is commoditizing and we will not defend a premium on it. What you cannot build in three months is the codebase retrieval that has been tuned across millions of repositories, the certified governance your CISO needs (SOC2, zero-retention DPA, audit trails), and the vendor accountability that puts the compliance risk on us, not you. Build the demo and you own the maintenance, the model-cost negotiation, the security attestations, and the talent to keep pace with a curve where code cost halves yearly. The subscription is not for the code; it is for not having to staff a permanent platform team to chase a moving frontier. Run our 30-day pilot: if it does not beat your build on PRs-merged-per-engineer at a lower fully-loaded cost, do not renew.

**PART C - Riskiest Assumptions**

1. **Enterprises pay a premium for a workflow layer above a commoditizing model.** Must be true: governed velocity (not raw authoring) becomes the durable budget line, and switching costs hold as code-cost falls. Most devastating if wrong (Discovery Plan A1); if false, Cursor becomes a thin reseller.

2. **Composer reaches near-frontier quality and protects gross margin.** Must be true: Anysphere out-executes on a capital-and-talent-intensive bet against its own suppliers. Unproven (Gap Analysis rates it XL/may-not-land). Without it, Scale Economics stays at 1 and margins compress with supplier pricing.

3. **Governance/security clears org-wide procurement before suppliers close the gap.** Must be true: SSO/SCIM/audit/DPA ship and pass CISO review within 12-24 months, converting the veto-holder (the weakest-served persona) into an approver.

**Credibility:** High on desirability and execution speed (fastest SaaS ramp on record, est $29B raise, proven dev love). Unproven on the two legs that actually create Power: owned-model economics and enterprise governance depth. Leadership has the capital and talent density to attempt both, but the thesis requires them to win a race against their own suppliers on the suppliers' turf. The $29B valuation underwrites durable enterprise NRR that does not yet have evidence behind it; this is a bet on execution converting Brand into Switching Cost, not on a moat already in place.

Sources:
- Helmer's 7 Powers: https://7powers.com - scoring framework and calibration
- [When Code Gets Cheap, What Comes After SaaS?](https://www.linkedin.com/pulse/when-code-gets-cheap-what-comes-after-saas-sean-o-neill-kfsve/) - Code Cost Curve and moat erosion logic
- [Build vs Buy](https://www.linkedin.com/pulse/build-vs-buy-make-beer-taste-better-sean-o-neill/) - DIY threat assessment for the CIO rebuttal
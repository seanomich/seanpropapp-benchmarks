Hamilton Helmer's 7 Powers framework identifies seven distinct sources of durable competitive advantage, scale economics, network effects, counter-positioning, switching costs, branding, cornered resource, and process power, that allow a business to sustain above-normal returns over time rather than see margins competed away (see [7 Powers](https://7powers.com/)).

**PART A: 7 Powers Assessment**

**Overall defensibility read:** Zero Powers currently score at 3 or above. The strongest candidates, Branding, Switching Costs, and Scale Economics, all cap at **2**: real but non-structural advantages that a well-resourced competitor could match within 12-24 months. This is consistent with the Value Stack and Competitive Landscape modules: Cursor occupies the "Focused Application" layer, rents its core technology (foundation models) from suppliers who can build competing UX directly, and has not yet shipped the compliance infrastructure (SOC2 Type II, VPC/on-prem, audit logging) that would create a genuine trust-based moat. On the current evidence base, Cursor is structurally undefensible: its edge is execution speed and developer love, not a durable Power.

| Power | Score (1-5) | Trend | Assessment |
|---|---|---|---|
| Branding | **2** | → | Strong developer-love brand drives 5/5 PLG fit (ICP, JTBD), but Buying Office personas rate compliance trust 2-3/5; Copilot wins on Microsoft's institutional trust, not capability (Competitive Landscape). Net: real with users, absent with budget-holders. |
| Switching Costs | **2** | ↓ | Land-and-expand adoption (Priya Nair quote) shows workflow habit forming, but no proprietary data lock-in; Code Cost Curve compresses rearchitecture cost, and IDE-level switching is already low per Competitive Landscape. |
| Scale Economics | **2** | ↓ | No infrastructure cost advantage; inference is usage-based and rented from OpenAI/Anthropic/Google, so unit costs do not fall with scale the way proprietary infra would (Value Stack, Initial Framing). |
| Process Power | **1** | ↑ | No compliance, audit, or customer-success infrastructure shipped today (Gap Analysis: SOC2 Type II, VPC/on-prem, audit logging all roadmap items). Could strengthen if the 12-21 month build/certify plan executes on time. |
| Counter-Positioning | **1** | ↓ | Microsoft loses nothing by bundling Copilot Enterprise with its existing stack; there is no incumbent revenue Cursor's model forces them to cannibalize. Gap widens as Microsoft's distribution advantage compounds. |
| Network Effects | **1** | → | No cross-client data effects, marketplace dynamics, or community benefits documented; one developer's usage does not make the product better for another (no evidence in any prior module). |
| Cornered Resource | **1** | → | No proprietary model, dataset, license, or exclusive partnership; Cursor explicitly orchestrates third-party frontier models (Initial Framing, Value Stack). |

Activity Moat (workflows/integrations) sits under Switching Costs; Complexity/Accountability Moats sit under Process Power, both currently unbuilt; Speed Moat sits under Branding/dev-love; no Proprietary Data Moat exists to place.

**PART B: DIY and Agentic Replication Risk (Digital value chain)**

| Capability | DIY Risk (Team+AI / Agents Only) | Time & Quality vs. Cursor | What They'd Miss |
|---|---|---|---|
| Autocomplete (Tab) | High / High | 1-3 months, near parity | Little; Copilot already matches this (Competitive Landscape) |
| Multi-file agentic editing | Medium / Medium-High | 6-12 months team-built; Claude Code/Codex CLI already a partial substitute today | Polished review workflow, codebase-aware UX Cursor has tuned over time |
| Codebase-context retrieval | Medium / Low-Medium | 6-9 months | Retrieval accuracy at scale; standard RAG patterns are replicable |
| Compliance/audit layer | Low / Low | N/A, Cursor hasn't shipped this either | Nothing yet; this is a wash, not a Cursor advantage |

Your team could plausibly stitch together Claude Code, Codex CLI, and internal scripts to approximate 70% of Cursor's autocomplete and single-file value within three months, that part of the pitch is true, and the Competitive Landscape module flags this as a genuine medium-to-high threat by 2027. But "approximate" is doing heavy lifting: Cursor's edge today is the integrated review workflow and codebase-aware context retrieval refined across a large PLG user base, not any single feature you can copy in isolation.

More importantly, neither Cursor nor a DIY stack currently offers the compliance layer, SOC2 Type II, VPC/on-prem routing, audit logging, that your own security team will eventually require (Gap Analysis). Building that internally alongside a coding tool is a 12-21 month program with ongoing audit obligations, not a three-month sprint; you'd be taking on Cursor's unsolved problem as your own.

The honest answer to the CIO: pay Cursor now for the workflow and PLG-validated productivity gains, but do not pay for governance claims that don't exist yet, and revisit the buy decision once SOC2 Type II ships and enterprise pricing reflects that maturity, not before.

**PART C: Riskiest Assumptions**

1. **Cursor closes the enterprise trust gap before Microsoft/Anthropic/OpenAI bundle equivalent agentic UX into owned distribution.** Must hold: SOC2 Type II and audit infrastructure ship within the 12-21 month window (Gap Analysis) while Anthropic/OpenAI's CLI-native agent UX stays behind Cursor's polish. Credibility: unverified; no confirmed ARR, funding, or headcount data (Initial Framing flags this explicitly). This is the single highest-stakes assumption and currently unproven.

2. **PLG adoption converts to durable, expanding enterprise revenue, not just seat-level pricing pressure.** Must hold: 15-25% PLG-to-paid conversion and net retention above 110% (Discovery Plan thresholds) despite Windsurf/Copilot pricing competition. Credibility: plausible given SMB/prosumer 5/5 fit, but Buying Office JTBD is a trust job, not a productivity job, so PLG traction may not translate upmarket without Assumption 1 also holding.

3. **Model providers don't natively replicate Cursor's orchestration UX at competitive cost.** Must hold: Anthropic/OpenAI continue underinvesting in polished IDE/agent UX rather than treating it as core distribution. Credibility: weak; Value Stack and Competitive Landscape both flag this as a rising, not receding, threat, and Cursor has no structural lever (no Cornered Resource, no Counter-Positioning) to prevent it.

Cursor's team has demonstrated genuine execution speed and product-market fit with developers, that is real evidence. But speed without a durable Power is a rented advantage: absent progress on Assumption 1, the business risks compressing into a commoditized dev-tools multiple rather than the platform/governance multiple its investment thesis requires.

**Sources**
- [7 Powers](https://7powers.com) - framework and scoring calibration
- [When Code Gets Cheap, What Comes After SaaS?](https://www.linkedin.com/pulse/when-code-gets-cheap-what-comes-after-saas-sean-o-neill-kfsve/) - Code Cost Curve and moat erosion framing applied to Switching Costs and Process Power
- Prior module outputs (Value Stack, Competitive Landscape, Gap Analysis, JTBD, ICP) - evidentiary basis for all scores and assumption analysis
**Value Creation Analysis**

The highest-value activity is not code generation, it is reviewer time reclaimed. Per the JTBD and Customer Quotes modules, the quantified benefit is PR cycle time reduced by roughly one-third and stalled tickets resolved same-day (Priya Anand, single unaudited 6-week pilot). Translating this to value: if a mid-market engineering org of 150 engineers has PRs sitting an average 2 days pre-Cursor, a one-third reduction returns roughly 0.6-0.8 days per PR per engineer. At a loaded senior engineer cost of est $150-200K/yr, this implies value creation in the range of est $8K-15K per engineer per year, before accounting for faster time-to-market. This is a single unaudited data point, not a validated benchmark; treat as directional only until the Discovery plan's CTO interviews produce corroborating cases.

**Cost to Serve**

Indicative, based on public information; no Anysphere cost data is available (private company, no filings).

- Foundation model inference (OpenAI, Anthropic): the largest and least controllable cost line, per the Value Stack module. Token costs scale directly with Agent mode usage, the feature driving Cursor's differentiation, meaning the highest-value feature carries the highest marginal cost.
- Context/retrieval infrastructure: embedding and indexing costs across customer codebases, ongoing storage and compute for the "cornered resource" moat identified in Moat Deep Dive.
- Support and enterprise onboarding: currently thin (per Gap Analysis, no ROI dashboard, no full admin console), but this cost rises as enterprise mix grows.
- Compliance/certification build-out (SOC 2 Type II, FedRAMP-equivalent): a one-time and ongoing audit cost, flagged as Critical severity in Gap Analysis, not yet incurred.

**Assumption flag:** margin structure depends entirely on undisclosed OpenAI/Anthropic pass-through contract terms (Initial Framing, Value Stack both flag this as unknown). If Cursor pays list API rates with no volume discount, gross margin on Agent-mode-heavy usage could be materially thinner than the blended $20-40/seat/mo price suggests.

**Pricing Mechanic Design**

Recommend a hybrid: base seat fee (predictability) plus metered Agent-mode task consumption (value alignment), replacing pure per-seat with a floor-plus-usage model.

- Base tier ($20-40/user/mo): covers Tab, Cmd+K, chat, unlimited light usage. Preserves the predictability buyers expect and matches current pricing (Competitive Landscape Row A).
- Agent-mode consumption layer: billed per completed multi-step task or per compute-unit, not per token, so customers pay for outcomes (PRs advanced, tickets closed) rather than raw model spend. This directly counters the "build-it-themselves" DIY risk (Medium-High per Competitive Landscape Part B) because in-house agent orchestration still incurs the same token costs without Cursor's context/retrieval advantage.
- Enterprise tier: adds governance/audit trail access (once built) as a premium add-on, monetizing the compliance investment rather than treating it as pure cost.

This is defensible only if the context engine's task-completion advantage over Copilot/Claude Code/Devin is measurable and holds (per Moat Deep Dive Part B), since usage-based pricing invites direct cost comparison against cheaper single-model alternatives.

**Pricing Comparison**

Against the benchmark set (Competitive Landscape Part A): GitHub Copilot is bundled near-zero marginal cost inside Microsoft/GitHub agreements, effectively a parity-or-below price floor Cursor cannot match on price alone. Claude Code and OpenAI Codex are usage/token-based with no seat layer, undercutting Cursor's fixed base for light users. JetBrains AI Assistant is a lower-priced add-on with weaker agentic depth. Cursor's current $20-40/seat/mo plus overage sits at a premium versus Copilot's bundled economics but is defensible only where Agent mode's completion quality is visibly superior (IC JTBD fit 5/5). Recommend continuing premium positioning for Agent mode specifically, while holding Tab/Cmd+K pricing near parity, since that layer is commoditizing fastest (12-month pricing pressure horizon, Moat Deep Dive).

**Scenario Analysis**

Enterprise deal size est $250K-2M+ (Market Sizing); Year 1 figures assume enterprise-tier customers only (not prosumer tail).

| Scenario | Avg deal size | 10 customers | 25 customers | 50 customers |
|---|---|---|---|---|
| Conservative | est $250K | est $2.5M | est $6.3M | est $12.5M |
| Base case | est $450K | est $4.5M | est $11.3M | est $22.5M |
| Optimistic | est $800K | est $8M | est $20M | est $40M |

Conservative assumes CISO fit gap (2/5) blocks most Core TAM deals, revenue concentrated in Early Adopter mid-market fintech. Optimistic assumes SOC 2 Type II lands within 12-18 months and Cornered Resource advantage holds against Copilot/Claude Code. These figures are illustrative scaffolding, not validated forecasts; they depend entirely on the unproven CTO budget-reallocation assumption (Discovery plan, riskiest assumption #1).

**Migration Path**

Existing seat-based customers should be grandfathered on current pricing with an opt-in Agent-mode consumption add-on, not a forced switch. Introduce the hybrid model as the default for new enterprise logos first (lower switching-cost sensitivity, still in negotiation), then offer existing accounts a consumption credit pool at renewal to smooth the transition. Avoid a hard cutover: switching-cost power is already weak (score 2, Moat Deep Dive), and a forced repricing event would accelerate churn to Copilot or Claude Code at the exact renewal moment competitive threats are highest.

**Questions to Improve This Analysis**

1. What are actual OpenAI/Anthropic pass-through rates and volume discounts in Cursor's contracts?
2. What is Cursor's real enterprise vs. prosumer revenue split today?
3. What percentage of Agent-mode tasks currently fail or require rework, and does this vary by codebase size?
4. What is the actual gross margin per seat at current usage levels, by tier?
5. Would CTOs accept consumption-based billing, or does budget predictability dominate willingness-to-pay (per Discovery plan pricing test)?
6. What is the true cost and timeline to achieve SOC 2 Type II, and does it change the cost-to-serve baseline materially?
7. What NRR and expansion rate exist today among the handful of enterprise pilots (e.g., Priya Anand's account) post-pilot?
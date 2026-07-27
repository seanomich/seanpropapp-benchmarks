**Value Creation Analysis**
For the Senior Engineer (the user), the value is recovered engineering hours: codebase-aware multi-file edits in large repos versus Copilot autocomplete plus browser-chat context-switching. Illustrative claim from prior modules: est 20% more merged PRs per engineer per quarter. For the VP Eng/CTO (the budget holder), value is output-per-engineer at flat or falling headcount: at a fully-loaded engineer cost of est $150–250K/yr, a credible 10–20% productivity lift is worth est $15–50K of capacity per seat per year. That is the value-capture ceiling, and it dwarfs the current $20–40/seat/mo price. The constraint is not value created; it is value proven. Until the ROI/velocity instrumentation (Gap Analysis, non-negotiable v1) ships, willingness-to-pay sits on attitudinal claims, which price elasticity will erode in procurement.

**Cost to Serve** (indicative based on public information; private-company COGS not disclosed, requires validation)
- Model inference (frontier API resale to Anthropic/OpenAI): the dominant and only partly-controllable COGS, scaling with usage not seats. This is the structural margin risk flagged throughout prior modules. Power users on agent/Composer modes can consume inference well above their flat seat price, inverting unit margin on the heaviest cohort.
- Proprietary apply/tab/retrieval model inference (Cursor-owned): lower marginal cost, improves gross margin where it displaces frontier calls. The COGS-control lever.
- Cloud infra, retrieval/indexing, storage: moderate, scales with codebase size and active seats.
- Support, onboarding, enterprise success/SE: low for PLG prosumer, rising sharply for $100K+ enterprise deals (security review, SSO/SCIM integration, procurement).
Assumption to flag: blended gross margin after inference is unknown. If frontier resale spread is thin or negative on heavy users, headline ARR overstates economic quality. What changes the estimate most: share of inference served by Cursor's own models, and the heavy-user usage distribution.

**Pricing Mechanic Design**
Recommended: a seat-plus-metered-inference hybrid, not pure seats. Base platform/seat fee (covers governance, admin, the editor surface, baseline usage) plus a metered usage layer priced on a value-correlated unit (agent runs, accepted multi-file edits, or tokens, with a generous included allowance). Rationale: (1) seats alone decouple revenue from value and expose margin on heavy users; (2) metering aligns revenue with inference COGS and with realized value (more accepted edits, more spend); (3) an included allowance keeps the bill predictable for the PLG wedge. Defensibility: price the metered layer against proprietary apply-model quality and governance/audit, not against raw chat or orchestration (which the Code Cost Curve commoditizes, per Value Stack and Moat). This is the "charge for editing quality, governance, and accountability, not for chat" prescription. Against DIY/CLI bypass, the seat fee must bundle the things providers do not ship: per-customer learning, RBAC/audit, SOC 2.

**Pricing Comparison**
Competitor benchmarks (from Competitive Landscape): Copilot $10–39/seat/mo (often bundled into GitHub Enterprise, the anchoring threat); Windsurf est $15/seat; JetBrains/Amazon Q $9–30/seat; Tabnine enterprise-custom; Claude Code/Codex CLI usage/API plus subscription. Cursor today at $20 Pro / $40 Business sits at parity-to-slight-premium on sticker, but the metered layer pushes effective enterprise ACV above Copilot. Positioning: premium on quality and codebase-awareness, parity-to-penetration on the entry seat to protect the bottom-up funnel. The risk is Microsoft's bundling making Copilot effectively free at the buying office; Cursor cannot win on price there, only on provable velocity delta.

**Scenario Analysis** (Year 1 ARR potential; enterprise ACVs per ICP/Pitch B)

| Scenario | Avg ACV | 10 customers | 25 customers | 50 customers |
|---|---|---|---|---|
| Conservative (low adoption, price-sensitive) | est $40K | est $400K | est $1.0M | est $2.0M |
| Base (moderate adoption, competitive pricing) | est $150K | est $1.5M | est $3.75M | est $7.5M |
| Optimistic (strong adoption, premium positioning) | est $400K | est $4.0M | est $10M | est $20M |

These model net-new governed enterprise logos only; they exclude the existing prosumer/PLG base. Conservative assumes seat-only pricing and Copilot displacement friction; Optimistic assumes the hybrid mechanic lands with strong seat density and usage expansion (NRR >120%). Sensitivity is dominated by ACV (which hinges on enterprise conversion and proven ROI), not logo count.

**Migration Path**
Avoid a revenue cliff by grandfathering, not repricing. Keep existing per-seat plans intact; introduce the metered layer first as additive enterprise tiering (new governance/usage SKU) for new and upgrading accounts. For existing seats, set the included usage allowance at or above current consumption so the typical user sees no bill change; only heavy users (today's margin-loss cohort) move toward usage-reflective pricing, which is the intended correction. Sequence: (1) instrument usage and publish dashboards so customers see consumption before they are billed on it; (2) launch hybrid for new enterprise deals; (3) migrate renewals with a price-neutral default and opt-in usage tiers; (4) only then taper allowances. This protects PLG love while shifting margin-negative accounts onto value-aligned terms.

**Questions to Improve This Analysis**
1. What is blended gross margin after inference COGS, and how does it vary between prosumer flat-rate and heavy enterprise users?
2. What share of inference is served by Cursor's own apply/tab models versus resold frontier APIs, and what is the trajectory?
3. What is the usage distribution per seat (median vs P90 token/agent-run consumption) that would set the metered allowance and pricing floor?
4. What is enterprise NRR and the prosumer-to-enterprise conversion rate (decisive for ACV scenarios)?
5. What is observed (not stated) willingness-to-pay for a usage layer: do existing power users churn or expand when metered?
6. What inference unit-cost trend have providers signaled, and what contractual floor protects Cursor's resale spread?
7. In head-to-head pilots, what is the measured velocity delta versus bundled Copilot, and does it survive procurement discounting?

Sources:
- [GitHub Copilot pricing and plans](https://github.com/features/copilot) - competitor seat pricing and bundling benchmark.
- When Code Gets Cheap, What Comes After SaaS?: https://www.linkedin.com/pulse/when-code-gets-cheap-what-comes-after-saas-sean-o-neill-kfsve/ - charge for value layers (editing quality, governance), not commoditizing chat/orchestration.
- Hidden Revenue Leaks: https://www.linkedin.com/pulse/hidden-revenue-leaks-test-your-assumptions-sean-o-neill/ - testing pricing and willingness-to-pay assumptions behind the metered mechanic.
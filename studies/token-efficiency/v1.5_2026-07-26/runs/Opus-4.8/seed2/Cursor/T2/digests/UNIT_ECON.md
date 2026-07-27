**DIGEST — Unit Economics**

**Value Creation**
- User (Sr Eng): recovered hours, codebase-aware multi-file edits vs Copilot autocomplete. Est 20% more merged PRs/eng/quarter.
- Buyer (VP Eng/CTO): output/eng at flat headcount. Fully-loaded eng cost $150–250K/yr; 10–20% lift = $15–50K capacity/seat/yr. Value-capture ceiling dwarfs current $20–40/seat/mo.
- Constraint: value proven, not created. WTP rests on attitudinal claims until ROI/velocity instrumentation (Gap Analysis, non-negotiable v1) ships.

**Cost to Serve** (indicative; COGS undisclosed, validate)
- Frontier API resale = dominant, only partly-controllable COGS; scales with usage not seats. Heavy power users (agent/Composer) can invert unit margin.
- Cursor-owned apply/tab/retrieval models = COGS-control lever; lower marginal cost.
- Infra/retrieval/storage moderate. Support low PLG, rising sharply for $100K+ enterprise.
- Blended gross margin unknown. Top sensitivities: share served by Cursor's own models; heavy-user usage distribution.

**DECISIONS**
- Pricing mechanic: seat-plus-metered-inference HYBRID, not pure seats. Base seat fee + metered layer (agent runs/accepted multi-file edits/tokens) with generous included allowance.
- Price metered layer on apply-model quality + governance/audit, NOT raw chat/orchestration. "Charge for editing quality, governance, accountability, not chat." Seat fee bundles per-customer learning, RBAC/audit, SOC 2 vs DIY/CLI bypass.
- Positioning: premium on quality/codebase-awareness; parity-to-penetration on entry seat to protect PLG funnel. Cannot beat Microsoft bundling on price, only provable velocity delta.

**Pricing Benchmarks**
- Copilot $10–39/seat (bundled into GitHub Enterprise = anchoring threat); Windsurf ~$15; JetBrains/Amazon Q $9–30; Tabnine custom; Claude Code/Codex CLI usage+sub.
- Cursor: $20 Pro / $40 Business; metered layer pushes enterprise ACV above Copilot.

**Scenarios** (Yr1 ARR, net-new governed enterprise logos only; excludes PLG base)
- Conservative (seat-only, $40K ACV): $400K/$1.0M/$2.0M at 10/25/50 customers.
- Base ($150K): $1.5M/$3.75M/$7.5M.
- Optimistic ($400K, hybrid lands, NRR >120%): $4.0M/$10M/$20M.
- Sensitivity dominated by ACV, not logo count.

**Migration (DECISION: grandfather, don't reprice)**
- Keep per-seat plans intact; metered layer additive enterprise SKU for new/upgrading. Existing-seat allowance set ≥current consumption (no bill change); only heavy/margin-loss cohort moves to usage pricing.
- Sequence: (1) instrument+publish dashboards before billing; (2) launch hybrid for new enterprise; (3) migrate renewals price-neutral default + opt-in tiers; (4) then taper allowances.

**Open Questions (decisive)**
- Blended GM after inference (prosumer vs heavy enterprise); Cursor-own vs resold inference share+trajectory; per-seat usage distribution (median vs P90) setting allowance/floor; enterprise NRR + prosumer→enterprise conversion; observed metered WTP (churn vs expand); inference unit-cost trend + contractual resale-spread floor; measured pilot velocity delta vs bundled Copilot post-discount.
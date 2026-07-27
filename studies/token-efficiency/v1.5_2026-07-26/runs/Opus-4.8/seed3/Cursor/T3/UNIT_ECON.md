**Value Creation Analysis**
The dominant value driver for Cursor's buyer is engineering cycle-time compression, not raw lines of code. The board-defensible proof point established earlier is median PR time falling from 4 days to under 1 day, with refactors moving from a full day to an afternoon. Quantified: a loaded fully-burdened engineer costs est $150K–$300K/year (NA/Western Europe). A conservative 15–25% throughput gain on a 200-engineer org is est 30–50 engineer-years of capacity reclaimed, worth est $4.5M–$15M/year. Against that, current monetization of est $300–600/developer/year ($60K–$120K for 200 seats) captures a tiny fraction of value created. The strategic gap is not whether value exists; it is that Cursor prices on seats (a proxy for headcount) rather than on the velocity or agent-work it enables. The secondary, higher-defensibility value is governed autonomy: letting agents write a rising share of code with audit, attribution, and reversibility, which unblocks the est $6–9B enterprise/regulated pool.

**Cost to Serve** (indicative based on public information; validate on re-run)
The single largest variable cost is frontier-model inference passed through from Anthropic/OpenAI. This is the defining margin risk: Cursor does not own the model layer.
- Model inference (COGS): est 30–55% of premium-usage revenue, depending on plan mix and how much heavy agentic usage sits inside flat subscription tiers vs. metered credits. ASSUMPTION: this is the most uncertain figure and the one most worth validating.
- Cloud/compute and indexing (codebase embeddings, retrieval): est 5–10% of revenue.
- Support, success, and enterprise onboarding (SSO/SCIM, security review): low for prosumer/self-serve, materially higher for enterprise; est 8–15% of enterprise revenue.
- R&D and platform (not cost-to-serve but gross-margin-adjacent): heavy, given the three-gap build agenda.
Net: blended gross margin is likely est 50–70%, far below classic SaaS (80%+), because COGS scales with usage. What changes the estimate most: negotiated model-pricing/volume discounts, owned/fine-tuned models on edit-acceptance data (the structural fix), and how aggressively flat tiers cap heavy usage.

**Pricing Mechanic Design**
Recommended three-part architecture that aligns revenue to value while staying predictable:
1. Platform/governance fee (per active developer/month) for the editor, admin, analytics, SSO/SCIM, and audit. This is the predictable, budgetable base and the enterprise-trust anchor.
2. Agent-work metering (usage credits) for premium model calls and background/agent runs, passed through with margin. This protects gross margin against COGS and scales with consumption.
3. Outcome-aligned enterprise tier: a governed-deployment package (VPC/in-network, zero-retention, board-defensible velocity dashboard) priced on engineering-org size and value realized, not just seat count.
This earns more as customers route more agent work and more of the codebase through the governed surface, ties revenue to the embedded-pipeline switching cost, and defends against DIY: raw-API rebuild captures est 70–80% of generation value but never the loved flow, the governance layer, or the audit trail a VP Eng can defend.

**Pricing Comparison**
Benchmark pricing (per user/month, indicative from public sources): GitHub Copilot est $10 individual / $19 Business / $39 Enterprise; Cursor est $20 Pro plus Business/Enterprise tiers with a usage/credit overlay. Copilot is bundled into Microsoft procurement and Azure/M365 commitments, making it the cheap default. Positioning recommendation: parity-to-premium on the platform fee (justified by superior agentic UX and governance), with a usage overlay that captures heavy agent consumption Copilot's flat pricing under-monetizes. Cursor should not chase Copilot to the price floor; competing on price against a bundled incumbent is unwinnable. Premium is defensible only where governed velocity is provable.

**Scenario Analysis** (Year 1 ARR, indicative; per-customer ARR assumed by segment)

| Scenario | Assumed ARR/customer | 10 customers | 25 customers | 50 customers |
|---|---|---|---|---|
| Conservative | est $60K (price-sensitive, seat-only) | est $0.6M | est $1.5M | est $3.0M |
| Base | est $180K (platform + usage, mid-market) | est $1.8M | est $4.5M | est $9.0M |
| Optimistic | est $500K (governed enterprise tier, premium) | est $5.0M | est $12.5M | est $25.0M |

Notes: Conservative assumes parity pricing and limited expansion (NRR ~100%). Base assumes platform fee plus agent metering with NRR est 110–120%. Optimistic assumes enterprise governed-tier adoption and seat-plus-usage expansion (NRR 130%+). All figures exclude prosumer self-serve revenue, which is incremental.

**Migration Path**
Avoid a revenue cliff by layering, not replacing. Keep seat pricing as the predictable floor; introduce agent-work credits as additive (existing usage grandfathered into generous bundled credits so no customer's bill rises at cutover). Move enterprises to the governed tier at renewal, where the velocity dashboard quantifies value and justifies the premium. Sequence: (1) hold seat price, add metered overage only above high thresholds; (2) bundle credits into existing tiers for 1–2 cycles to set anchor expectations; (3) at renewal, reprice on platform + governance + usage. This converts the most-loved accounts first and uses NRR expansion, not base-price hikes, to grow ARPU.

**Questions to Improve This Analysis**
1. What is the actual blended gross margin and model-inference COGS as a percentage of revenue, and what volume/pricing terms exist with Anthropic/OpenAI?
2. What is the enterprise-vs-prosumer revenue split and ARPU by segment today?
3. What is net revenue retention by cohort, and how much expansion comes from seats vs. usage?
4. What share of heavy agentic usage currently sits inside flat tiers (uncaptured margin leakage)?
5. What is CAC and payback by segment, especially enterprise sales-led motion?
6. In paid pilots, what premium over free/bundled Copilot will VP Eng buyers actually commit to (behavioral, not stated)?
7. At what metered price point do Agentic Tool Builders defect to model-owner CLIs instead of Cursor's surface?

**Sources**
Grouped by section.
- Pricing comparison: GitHub Copilot and Cursor public pricing pages (marketing sources, list prices only; enterprise discounts unverified).
- Value creation / pricing mechanic: [When Code Gets Cheap, What Comes After SaaS? (Sean O'Neill)](https://www.linkedin.com/pulse/when-code-gets-cheap-what-comes-after-saas-sean-o-neill-kfsve/) - value-stack and metering-the-surface thesis.
- DIY threat framing: [Build vs Buy (Sean O'Neill)](https://www.linkedin.com/pulse/build-vs-buy-make-beer-taste-better-sean-o-neill/) - raw-API capture vs. loved flow.
- Scenario/unit-economics structure: prior Market Sizing, Value Stack, and Moat modules in this thread (enterprise pool est $6–9B; monetization est $300–600/developer/year).
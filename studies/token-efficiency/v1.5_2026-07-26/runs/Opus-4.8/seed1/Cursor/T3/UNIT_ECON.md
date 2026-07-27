**Value Creation Analysis**
The activity that creates the most value is not lines of code generated (commoditizing per Value Stack) but compressed cycle time delivered with governance that survives security review. From illustrative Customer Quotes: PR-to-merge from 6 days to under 2, est 30% more output on flat spend. For a 100-engineer team at est $160K loaded cost, a 20% effective-capacity gain is worth est $3.2M/year in output, against est $48-72K/year in seat spend - a 40-60x value-to-price ratio. The defensible value (governance, audit, on-prem) is harder to quantify but unlocks deals that are otherwise un-closeable: for a regulated insurer, the value is binary (can deploy at all vs. cannot). Value migrates from "code produced" to "code produced safely, auditably, inside the boundary."

**Cost to Serve** (indicative based on public information; private-company COGS not disclosed - validate on re-run)
- Inference passthrough to Anthropic/OpenAI/Google: the dominant variable cost and the swing margin variable flagged across prior modules. Heavy agentic users can consume more in model calls than their seat price, which is why usage-based premium pricing exists.
- Cloud/hosting/indexing (codebase embeddings, retrieval): moderate, scales with repo size.
- Enterprise support, onboarding, security/compliance (SOC 2 upkeep, DPAs, future on-prem deployment engineering): low per-seat at PLG scale, materially higher per enterprise/on-prem logo.
- Owned-model training/serving (Composer, tab): fixed R&D plus serving cost, but reduces per-call passthrough over time - the strategic reason to own models.
Assumptions to flag: provider volume discounts/MFN terms unknown; gross margin after inference unverified (the single decisive unknown). On-prem shifts COGS toward deployment labor and per-customer engineering, compressing margin unless priced as premium ACV.

**Pricing Mechanic Design**
Recommended: a three-part hybrid that decouples revenue from seats.
1. **Platform/governance subscription** (per-seat or per-org floor): covers editor, SSO, policy, audit logging - the defensible layer. Priced on value (cost-per-feature, audit-readiness), not per-call cost.
2. **Metered model usage** (passthrough-plus on premium requests): protects gross margin against inference COGS, aligns cost with consumption, and is the buffer against agent-as-user eroding seat economics.
3. **Outcome-aligned enterprise tier**: on-prem/sovereign + governance sold as high-ACV contract (est $250K-$1M+), priced on deployment value not seats.
This scales with success (more agentic usage = more metered revenue), is defensible (governance/on-prem cannot be self-assembled or offered by providers without cannibalizing inference), and predictable if metered usage carries spend caps/budgets so finance can forecast. The risk: pure usage-based pricing is hard for buyers to predict - mitigate with committed-spend tiers and dashboards.

**Pricing Comparison** (competitor benchmarks, public/press-sourced, directional)
- GitHub Copilot: est $10-39/seat/mo, often EA-bundled - the budget anchor and penetration threat.
- Claude Code / Codex CLI: usage-based, model-owner economics (structurally cheaper per call).
- Cursor today: free Hobby; Pro est $20/mo; Teams est $40/seat/mo + usage.
Positioning: **premium-to-parity on subscription, parity-plus on usage**. Cursor cannot win on cost-per-call against model owners and should not try (per positioning: "not the cheapest"). It should price the governance/on-prem tier as clear premium, justified by deals providers and Copilot bundles structurally cannot serve. Avoid racing Copilot to the floor on seats.

**Scenario Analysis** (Year 1 ARR at 10 / 25 / 50 enterprise+team customers; illustrative)

| Scenario | Avg ACV | 10 cust | 25 cust | 50 cust |
|---|---|---|---|---|
| Conservative (price-sensitive, Teams-weighted) | est $60K | $0.6M | $1.5M | $3.0M |
| Base (competitive, mixed Teams+mid-market) | est $150K | $1.5M | $3.75M | $7.5M |
| Optimistic (premium, on-prem/regulated logos) | est $400K | $4.0M | $10M | $20M |

Conservative assumes mostly Teams seats with usage caps and discounting pressure from Copilot bundles. Base assumes mid-market governance tier uptake (est $50-250K ACV per ICP). Optimistic assumes regulated/air-gapped beachhead converts at premium ACV - contingent on on-prem shipping (12-24mo, currently roadmap, so optimistic is back-half-weighted not Year 1 for true air-gapped).

**Migration Path** (from seat-based to hybrid)
Avoid a revenue cliff by grandfathering, not repricing. (1) Keep existing per-seat as the floor; layer metered usage only on premium model calls above a generous included allowance, so current customers see no day-one increase. (2) Introduce the governance/on-prem tier as an upsell (expansion, not substitution) - targets NRR >120% rather than churn risk. (3) For heavy agentic accounts already exceeding seat economics, offer committed-spend bundles that lower their effective per-call rate in exchange for commitment - converts margin risk into predictable revenue. (4) Communicate as cost-per-feature reframing, with dashboards proving spend predictability before enforcing caps.

**Questions to Improve This Analysis**
1. What is verified gross margin after inference passthrough, by tier (Pro vs. Teams vs. heavy agentic)? This is the decisive unknown.
2. What are provider commercial terms - volume discounts, rate-limit exposure, MFN clauses - that set the pricing floor on metered usage?
3. What share of premium-usage revenue exceeds seat revenue for the top decile of accounts (agent-as-user erosion signal)?
4. What is current enterprise NRR, and does the governance tier expand it independent of model quality?
5. What incremental COGS does on-prem/sovereign deployment add per logo, and at what ACV does it clear target margin?
6. What is demonstrated willingness-to-pay for governance separate from raw capability (behavioral, not stated - signed pilots/LOIs)?
7. What is unit cost of owned-model serving vs. passthrough, and at what usage volume does substitution turn margin-accretive?

Sources
- [When Code Gets Cheap, What Comes After SaaS? (Sean O'Neill)](https://www.linkedin.com/pulse/when-code-gets-cheap-what-comes-after-saas-sean-o-neill-kfsve/) - value-beyond-free-code, Jevons/passthrough margin logic.
- [Hidden Revenue Leaks (Sean O'Neill)](https://www.linkedin.com/pulse/hidden-revenue-leaks-test-your-assumptions-sean-o-neill/) - testing pricing and WTP assumptions.
- [Build vs Buy (Sean O'Neill)](https://www.linkedin.com/pulse/build-vs-buy-make-beer-taste-better-sean-o-neill/) - DIY-threat defensibility in pricing.
- Competitor pricing (Copilot, Claude Code, Codex, Cursor): press-sourced and vendor pages, directional and unverified.
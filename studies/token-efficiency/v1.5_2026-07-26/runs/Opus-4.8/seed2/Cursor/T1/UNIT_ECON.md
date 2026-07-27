**Value Creation Analysis**
The activity creating most value is not autocomplete (commoditized, halving in cost yearly per the Code Cost Curve) but durable engineering throughput across large, real codebases. Per prior modules, the load-bearing value claim is a CFO-defensible productivity delta: the press-release anchor of est 2x working software shipped at constant headcount, merge-cycle time down est one third, onboarding compressed weeks to days. Quantified at the buyer level: one backfilled senior engineer avoided is est $150K–250K fully loaded per year per team. For a 200-engineer org, even a conservative 10–15% throughput gain implies est $3–7M/yr in avoided hiring or accelerated revenue. The catch (validated only as hypothesis): this delta is currently anecdotal and must beat bundled Copilot at near-zero marginal cost. The second value pool, still unbuilt, is the governed AI-authorship ledger that converts the CISO veto into a buyer; that value is compliance and risk-reduction, not productivity, and prices like infrastructure.

**Cost to Serve** (indicative based on public information; private-company COGS requires validation)
- **Inference (dominant variable cost):** Cursor rents frontier models from Anthropic/OpenAI, who capture the surplus. This is the structural margin risk flagged across modules. Assumption: heavy-user inference can exceed seat revenue absent routing; multi-model routing claimed to cut est 15%+ of token cost.
- **Compute/indexing:** whole-codebase retrieval and embedding storage scale with repo size; non-trivial for two-million-line customers.
- **Support and onboarding:** enterprise solutions engineering, SSO/admin setup; modest vs inference.
- **Governance/private-inference (future):** VPC/single-tenant inference for regulated logos carries material margin drag (Effort XL per Gap Analysis).
Flag: no public COGS/seat figure exists. The single estimate that would move everything is blended gross margin, hypothesized at >60% at the Business tier only if routing holds and heavy users are mixed with light. Treat as unverified.

**Pricing Mechanic Design**
Recommended: a three-part structure that prices like infrastructure, not seats.
1. **Platform access fee** per active engineer (predictable floor, includes a generous inference allowance) so finance can forecast.
2. **Metered inference pass-through with margin** above the allowance, aligning revenue with realized value (more code shipped = more usage) and protecting against the inference-cost exposure that pure seat pricing hides.
3. **Governance/audit tier** priced per organization (not per seat), owned by the CISO, expansion-priced as the system of record for every AI change.
This is defensible: the seat floor resists CLI token-only undercutting; the governance tier is the switching cost Microsoft's bundle cannot trivially replicate; metering aligns to value rather than headcount, which matters as agentic coding reduces seat counts. Against DIY (Aider/Cline at near-zero license), the defense is the governed ledger and context depth, not price.

**Pricing Comparison**
Positioning: **premium-to-parity on the seat, premium on governance.** Benchmarks from competitive module: Copilot $10–39/user/mo (bundled into GitHub/Azure EAs, near-zero marginal cost, the price anchor); Windsurf est $15–60; JetBrains bundled; model CLIs usage/token-priced. Cursor today is est $20 Pro plus Business/Enterprise seat-plus-usage. Recommendation: hold Business at est $40+/seat/mo (the validation threshold from the Discovery plan) and justify the premium with the velocity delta and governance tier rather than racing Copilot's bundled floor, which Cursor cannot win on price.

**Scenario Analysis** (Year 1 incremental ARR from new platform/governance positioning; illustrative, customer = mid-market/enterprise account)
Assumed avg account = 300 engineers.

| Scenario | Blended ARR/account | 10 cust | 25 cust | 50 cust |
|---|---|---|---|---|
| Conservative | est $150K (seat only, $40/seat, partial penetration) | $1.5M | $3.75M | $7.5M |
| Base | est $400K (seat + usage + basic governance) | $4M | $10M | $20M |
| Optimistic | est $750K (full platform + governance tier, expansion) | $7.5M | $18.75M | $37.5M |

Conservative assumes price-sensitive buyers cap at seat parity and governance does not convert. Base assumes governance ships and CISO adds to shortlist. Optimistic assumes infrastructure pricing accepted and NRR >100% via expansion. These layer on top of the existing nine-figure ARR base; they model the new model's incremental capture, not total company ARR.

**Migration Path**
Cursor today is effectively seat-plus-usage, so the transition is an extension, not a cliff. Sequence to avoid revenue shock:
1. **Grandfather** existing seat contracts at renewal, not mid-term.
2. **Bundle the inference allowance** into current seat price so no customer sees an immediate increase; introduce metered overage only above generous thresholds.
3. **Introduce governance as net-new upsell**, not a repackage of paid features, so it is purely additive ARR.
4. **Convert at renewal** to the platform fee plus metering, using realized usage data to show the new price tracks value already received.
The cannibalization risk is light users whose metered bill falls; offset by heavy users (the margin-risk cohort) finally priced to cost. Net effect should be expansion if the active-seat and heavy-user mix is as hypothesized.

**Questions to Improve This Analysis**
1. What is actual inference COGS per active seat at the Business tier, and what blended gross margin results after routing savings?
2. What is the current enterprise-versus-prosumer revenue split, and the NRR of Business/Enterprise cohorts?
3. From Van Westendorp testing, where is the median acceptable Business price, and does it hold above $40/seat against CLI token pricing?
4. What inference allowance threshold separates profitable light users from margin-negative heavy users?
5. Will CISOs pay an organization-level governance fee, and what audit-ledger depth is the minimum to trigger willingness-to-pay?
6. What is the measured, telemetry-backed productivity delta versus bundled Copilot, defensible at a CFO renewal?
7. What is the incremental cost and margin drag of VPC/private inference per regulated lighthouse account?

**Sources**
- [Cursor pricing](https://cursor.com/pricing) - seat and tier structure (marketing, treated skeptically)
- [GitHub Copilot pricing](https://github.com/features/copilot/plans) - $10–39/seat benchmark anchor (marketing)
- Sean O'Neill, [When Code Gets Cheap, What Comes After SaaS?](https://www.linkedin.com/pulse/when-code-gets-cheap-what-comes-after-saas-sean-o-neill-kfsve/) - Code Cost Curve and value-capture-up-stack framing
- Sean O'Neill, [Build vs Buy](https://www.linkedin.com/pulse/build-vs-buy-make-beer-taste-better-sean-o-neill/) - DIY/in-house threat to pricing floor
- Prior modules (Competitive Landscape, Value Stack, Moat, Discovery Plan) - benchmark pricing, margin hypotheses, and validation thresholds
**Value Creation Analysis**

The highest-value job this combined platform performs is eliminating the manual correlation step between flag state and product outcomes. Prior module evidence: CPO persona reduced flag-to-analytics lag from 3 days to under 20 minutes per feature shipped. At a blended $150/hr for PM plus data analyst time, 24 hours saved per feature across 40+ shipped features annually = est $144K in productivity cost recovered per enterprise account. This understates the real value: delayed insight means roadmap decisions made on incomplete evidence, compounding over quarters into misallocated engineering investment. The second value driver is incident blast-radius reduction. A mid-market SaaS production incident costs est $50-200K in engineering time, SLA credits, and customer churn; controlled rollout at 5% converts this from a random liability to a managed risk event.

**Cost to Serve** (indicative based on public information)

| Cost Element | Est. % of ARR | Key Driver | Assumption Flag |
|---|---|---|---|
| Infrastructure (streaming eval, analytics storage) | 18-25% | Sub-100ms flag evaluation at enterprise scale | Validate against AWS/GCP invoices pre-close |
| R&D (SDK maintenance, integration build) | 28-35% | 30+ language SDKs; shared data model | Elevated for 24-month integration window |
| Sales and Marketing | 20-25% | Dual-buyer CTO + CPO enterprise motion | Dual buyer raises CAC vs. single-product sale |
| Customer Success and Support | 8-12% | Enterprise onboarding; cross-sell CSM coverage | Increases during active cross-sell motion |

Gross margin: est 55-65% at current scale; target 70%+ as integration investment normalizes post-Year 2. Infrastructure costs are the swing variable for LaunchDarkly specifically; this requires validation before LOI.

**Pricing Mechanic Design**

Recommended model: Platform Fee plus Consumption tiers.

A flat platform fee covers SDK access, flag management infrastructure, and Pendo's in-app guide layer. Consumption scales on two dimensions independently: monthly flag evaluations (aligns with engineering value, scales with team growth) and monthly active users tracked in Pendo analytics (aligns with product team value, scales with customer success).

This model is predictable for buyers (platform fee is budgetable), aligns revenue with both buyer personas independently, scales with customer success without contract renegotiation, and is defensible against Unleash and GrowthBook free tiers because the platform fee pays for SDK maintenance and enterprise SLA that open-source alternatives cannot match. Avoid seat-based pricing for the combined platform: seats measure input, not outcome. A 500-seat contract used daily by two people is indistinguishable in a renewal conversation from one used by fifty.

**Pricing Comparison**

| Vendor | Mid-Market | Enterprise | Model |
|---|---|---|---|
| Statsig | est $6-30K ARR | Negotiated | Usage-based; free to 1M events |
| Amplitude + Experiment | est $60-150K ARR | est $150-500K ARR | Event-based SaaS |
| Harness / Split | est $40-100K ARR | est $100-300K ARR | Modular SaaS |
| LaunchDarkly (standalone) | est $50-80K ARR | est $80-120K ARR | Seat + MAU |
| Pendo (standalone) | est $40-80K ARR | est $60-100K ARR | Seat + event |
| Combined Bundle (target) | est $120-150K ARR | est $150-220K ARR | Platform + consumption |

Positioning: parity-to-slight-premium versus sum-of-parts for the first 18 months. Premium above $220K is only credible once the shared data model ships and is demonstrable in a renewal QBR. Parity pricing against Statsig is not viable: Statsig's usage-based free tier wins on price in every head-to-head where the integration story is not yet demonstrable.

**Scenario Analysis** (Year 1 incremental ARR from new bundled contracts, above retained base)

| Scenario | Bundle Contracts Signed | Avg Contract Value | Year 1 Incremental ARR |
|---|---|---|---|
| Conservative | 10 | $140K | $1.4M |
| Base case | 25 | $175K | $4.4M |
| Optimistic | 50 | $200K | $10M |

Conservative assumes price-sensitive mid-market buyers at parity pricing, minimal cross-sell conversion. Base assumes 15-20% of overlap accounts converting at renewal, consistent with press release module targets. Optimistic assumes strong CTO-CPO co-sponsorship and a premium uptick following an integration proof point. Year 1 incremental is additive to the retained $315-360M base (assuming >90% retention). Year 2 acceleration to $50-80M incremental requires 250-400 additional bundled accounts, achievable only if the shared data model ships on the 12-18 month timeline identified in the Gap Analysis module.

**Migration Path**

Do not force migration. Offer the bundle at each renewal as a pricing consolidation: same or better total cost versus two separate invoices, with a 3-year term incentive to lock in NRR. Convert consumption tiers upward in Year 2-3 as usage grows. The primary risk: accounts renewing on separate annual cycles before the bundle offer is ready are structurally harder to convert for 12-24 months. Mitigation: map all 1,400+ overlap accounts by renewal date in the first 90 days post-close and assign joint CTO-CPO coverage to every account renewing within 12 months. Accounts that renew separately before a credible bundle story exists are likely retained but at flat ARR, not expanded.

**Questions to Improve This Analysis**

1. What is LaunchDarkly's current infrastructure cost as a percentage of ARR? This is the largest unknown in the cost-to-serve model and determines whether the est 55-65% gross margin holds.
2. What percentage of current Pendo enterprise accounts also pay for LaunchDarkly, and what is the average combined spend? This sizes the immediate cross-sell ceiling.
3. What is the renewal date distribution across the est 1,400+ overlap accounts? This determines Year 1 bundle conversion timing and caps the incremental ARR ceiling.
4. In win/loss analysis, what percentage of buyers have demonstrated willingness to pay a premium for a native integrated platform versus two separate contracts at sum-of-parts pricing?
5. What is Statsig's current win rate in head-to-head renewals against LaunchDarkly in the mid-market PLG segment? This sets the competitive floor for bundle pricing.
6. What is the CAC difference between a dual-buyer CTO-CPO enterprise deal versus a single-buyer deal? Dual-buyer motion materially affects payback period and Year 1 margin.
7. Does LaunchDarkly's current contract structure already include MAU-based consumption tiers, or is it purely seat-based? This determines migration complexity and the risk of a revenue cliff on model transition.

**Sources**

Pricing benchmarks (all marketing material; treat as indicative)
- [LaunchDarkly Pricing](https://launchdarkly.com/pricing/) - tier structure and MAU-based model
- [Statsig Pricing](https://statsig.com/pricing) - usage-based free and commercial tiers
- [Pendo Pricing](https://www.pendo.io/pricing/) - seat and event-based model
- [Amplitude Pricing](https://amplitude.com/pricing) - event-based enterprise SaaS benchmarks

Methodology
- [When Code Gets Cheap, What Comes After SaaS?](https://www.linkedin.com/pulse/when-code-gets-cheap-what-comes-after-saas-sean-o-neill-kfsve/) - value stack and pricing moat framing
- [Hidden Revenue Leaks](https://www.linkedin.com/pulse/hidden-revenue-leaks-test-your-assumptions-sean-o-neill/) - assumption testing applied to pricing willingness-to-pay signals
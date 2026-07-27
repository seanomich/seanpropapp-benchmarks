**Value Creation Analysis**

The highest-value outcome the combined platform creates is collapsing post-release reconciliation from est 3 days to 3 hours, as established in the Customer Quotes module. Secondary value: eliminating emergency redeployments (on-call incident avoidance estimated at $50–150K per avoided incident for a mid-market engineering team, including engineer time, SLA penalties, and churn risk). Third: 40% more features validated per quarter through PM self-serve rollout control. For the investor frame, the most quantifiable value is retention attribution: the flagged cohort showing 23% higher 90-day retention converts adoption analytics from a reporting cost into a revenue protection mechanism, which is what justifies platform pricing rather than bundle pricing.

**Cost to Serve**

Indicative based on public information. Infrastructure: LaunchDarkly's global edge evaluation network is the most expensive line (est 18–22% of LaunchDarkly ARR); Pendo's browser instrumentation runs lighter (est 10–14% of Pendo ARR). Blended infrastructure for the combined platform: est 14–18% of ARR. Support and CSM: est 10–14% of ARR at enterprise SLAs. Onboarding and professional services: est $15–30K per account for identity resolution (one-time; elevated during the integration window). R&D: est 28–35% of ARR during the 18-month integration period, normalizing to est 22–26% at steady state. Estimated gross margin at steady state: 65–70%.

Assumption flags: edge network costs scale with flag evaluation volume per account; onboarding cost varies sharply based on identity model complexity per the Gap Analysis. Both require validation against LaunchDarkly's internal cost data post-close.

**Pricing Mechanic Design**

Recommended model: a unified platform subscription with two linked dimensions - Monthly Active Users (MAU) tracked via Pendo instrumentation and monthly flag evaluation volume tracked via LaunchDarkly. This model scales with customer success, is predictable for enterprise budget cycles, and aligns with both buyer personas (VP Product sees MAU; VP Engineering sees flag evaluations). Pricing floors should reflect compliance infrastructure costs no self-build can match, which is the most defensible floor against DIY displacement.

Suggested tiers: Growth (est $50–100K/yr, under 10K MAU, under 50M evaluations per month); Enterprise (est $100–300K/yr, up to 100K MAU, unlimited evaluations with overages); Strategic (est $300K+/yr, custom, FedRAMP-eligible). PM self-serve rollout controls included in tier rather than seat-priced separately, to remove friction at the feature that most directly drives adoption.

**Pricing Comparison**

| Competitor | Pricing Model | Entry Price | Enterprise Range |
|---|---|---|---|
| Statsig | Usage-based events; free tier | Free | est $50–200K/yr |
| LaunchDarkly (standalone) | MAU and evaluations | $10/seat/month | est $50–150K/yr |
| Pendo (standalone) | MAU and seats | est $7–25K/yr | est $50–500K/yr |
| PostHog | Events-based; self-hosted free | Free | est $0–50K/yr |
| Harness (flags included) | Platform subscription | est $25K/yr | est $100–500K/yr |

Positioning: premium parity versus Statsig, which lacks Pendo's in-app engagement, NPS collection, and roadmapping; moderate premium versus two standalone contracts. Target blended combined contract: est 1.2–1.4x the sum of two separate standalone contracts, justified by the unified data model and single CSM.

**Scenario Analysis**

| Scenario | Customers | Avg Contract | Year 1 Net New ARR |
|---|---|---|---|
| Conservative (price-sensitive; slow cross-sell) | 10 | est $120K | est $1.2M |
| Base case (moderate adoption; competitive pricing) | 25 | est $165K | est $4.1M |
| Optimistic (platform narrative lands; premium pricing) | 50 | est $220K | est $11M |

These represent net new unified platform contracts from cross-sell into existing dual-contract accounts, not total Pendo ARR. Total combined ARR trajectory per Market Sizing module: est $350–400M by Year 2 including base renewals.

**Migration Path**

Consolidate existing dual-contract accounts at their next renewal into a unified platform contract. Offer a 10–15% combined discount versus two standalone invoices as migration incentive, preserving gross margin above DIY alternatives while reducing procurement friction. For LaunchDarkly accounts not yet using Pendo: introduce Pendo MAU tracking as a 90-day data credit, converting to unified contract after the identity join is validated.

Do not attempt to reprice during integration year. Protect existing ARR first; introduce unified pricing tiers only after the identity-resolved event stream is in production and at least 20 reference accounts have validated data quality.

**Questions to Improve This Analysis**

1. What is LaunchDarkly's current NRR post-2022? If below 110%, the cross-sell thesis requires higher new-logo contribution to hit Year 2 targets.
2. What percentage of Pendo enterprise accounts already pay for LaunchDarkly separately? The est 500–1,000 dual-contract assumption is unvalidated and directly sizes the cross-sell TAM.
3. What is LaunchDarkly's fully loaded infrastructure cost per billion flag evaluations? This sets the pricing floor for the evaluation-volume dimension.
4. How do VP Product and VP Engineering typically split SaaS tooling budgets? Co-ownership of a single contract is the working assumption; structural budget separation would require a different commercial architecture.
5. What percentage of existing Pendo accounts use identity models incompatible with LaunchDarkly's UUID schema? This determines onboarding cost per account and whether professional services is a margin offset or drag.
6. What is Statsig's enterprise contract size and growth rate? This calibrates the competitive window and urgency around pricing finalization.
7. Are there regulated verticals (fintech, healthcare, government) where FedRAMP and HIPAA certifications allow pricing above these benchmarks? Compliance-anchored pricing is the most defensible premium and remains underexplored in prior modules.

**Sources**

- [LaunchDarkly Pricing](https://launchdarkly.com/pricing/) - public pricing tiers and MAU/evaluation model
- [Pendo Pricing](https://www.pendo.io/pricing/) - MAU-based subscription structure
- [Statsig Pricing](https://statsig.com/pricing) - competitive benchmark for unified platform positioning
- [PostHog Pricing](https://posthog.com/pricing) - open-source alternative benchmark
- [When Code Gets Cheap, What Comes After SaaS?](https://www.linkedin.com/pulse/when-code-gets-cheap-what-comes-after-saas-sean-o-neill-kfsve/) - pricing floor logic and DIY displacement framing
- Prior module outputs (Customer Quotes, Gap Analysis, Market Sizing, Competitive Landscape, Moat Deep Dive) - value creation metrics, cost assumptions, and scenario baselines
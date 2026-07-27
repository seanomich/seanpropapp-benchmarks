**Value Creation Analysis**

The highest-value outcome is signal compression across the analytics-to-release cycle. From prior modules: a 15x compression (3 weeks to 48 hours) in time-to-evidence on feature rollout performance; regressions caught at 200 accounts instead of 2,000; $200K+ feature bets eliminated from stale targeting segments. Quantified: 4 hrs/sprint saved in manual Pendo-to-LD segment export at $150-200/hr loaded engineering cost equals est $10-15K/year per PM-engineer pair, before accounting for avoided incident costs. At enterprise scale, uncontrolled rollout incidents likely exceed $100K/year per customer in eng remediation alone.

**Cost to Serve** (indicative based on public comparables; flag all figures for validation against audited financials)

Comparable public SaaS gross margins (Amplitude at est 70%; Datadog at est 74%) suggest combined platform gross margin of 68-72%. Primary cost drivers: cloud infrastructure for event streaming and flag delivery CDN (est 15-20% of ARR, elevated by LD's 99.999% SLA requirement); R&D for integration execution (est 25-30% of ARR in years 1-2, driven by post-M&A overhead); S&M for dual-buyer GTM (est 35-45% of ARR; higher than single-buyer SaaS due to separate CPO and VP Eng sales cycles); CS and support (est 10-12% of ARR, driven by 20+ language SDK coverage). Key assumption to validate: LD infrastructure cost for sub-millisecond flag evaluation is a material unknown; request AWS/GCP billing data in diligence.

**Pricing Mechanic Design**

Recommended unit: Monthly Active Contexts (MACs), LaunchDarkly's existing pricing dimension, extended to anchor the unified identity layer across both products. MACs measure distinct users or entities evaluated by the platform monthly, spanning behavioral analytics (Pendo) and flag targeting (LD). This unit scales with customer growth, aligns revenue with value delivered, is already familiar to LD buyers, and is defensible against DIY: MAC volume at enterprise scale requires SDK maturity and compliance infrastructure costing est $1-3M to replicate.

Proposed tiers: Growth (up to 100K MACs, est $40-80K/year, analytics plus flags plus basic experimentation); Platform (100K-1M MACs, est $80-150K/year, unified identity plus audit trails plus advanced experimentation); Enterprise (1M+ MACs, custom, includes SLA, governance, dedicated CSM).

**Pricing Comparison**

| Vendor | Model | Mid-Market ACV | Enterprise ACV | Positioning |
|---|---|---|---|---|
| Pendo+LD (proposed) | MAC-based | $80-120K | $150-300K | Premium: platform |
| Statsig | Free + usage | $20-60K | $80-150K | Penetration: dev-native |
| Amplitude | Seat + events | $60-100K | $120-200K | Parity: analytics-first |
| Split.io (Harness) | Seat-based | $30-60K | $80-120K | Penetration: flags-first |
| PostHog | Free + usage | $5-20K | $30-60K | Penetration: open-source |

Positioning decision: premium to Statsig and PostHog; parity to modest premium vs. Amplitude. Consolidated pricing should deliver 20-30% savings vs. buying Pendo and LD separately, providing a defensible premium argument against Statsig's lower entry points.

**Scenario Analysis**

| Scenario | Customers | Avg ACV | Year 1 Incremental ARR | Key Assumption |
|---|---|---|---|---|
| Conservative | 10 | $70K | est $700K | Price-sensitive; no consolidation mandate; bundle discount required |
| Base | 25 | $100K | est $2.5M | 40% of overlap accounts consolidate at bundle discount |
| Optimistic | 50 | $130K | est $6.5M | CTO mandate materializes; integrated cohort NRR reaches 120% |

Figures represent net-new incremental ARR from integration premium above the $200-250M existing ARR base. Cross-sell CAC ($5-15K vs. $40-80K new logo) makes even the conservative case economically sound.

**Migration Path**

Pendo (MAU-based) and LD (MAC/seat-based) require separate migration tracks until the unified identity layer ships.

Phase 1, Months 1-6: Introduce MAC-based bundle as an optional upgrade. Offer 15% consolidation discount for dual-contract accounts renewing. No forced migration; single invoice is the primary lever.

Phase 2, Months 6-18: Present side-by-side MAC vs. legacy comparison at each renewal. MAC pricing should favor growing accounts naturally (MAUs can plateau; MACs scale with product expansion). Target: 40%+ of overlap accounts converted by Month 18.

Phase 3, Month 18+: New customers on MAC-only. Legacy accounts migrate at renewal or absorb a 10-15% legacy uplift. Revenue cliff risk is low if growing accounts convert first. Map each account before communicating pricing changes; do not lead with migration at accounts where the switch increases cost.

**Questions to Improve This Analysis**

1. What are Pendo and LaunchDarkly's gross margins separately? (Validates 70% combined gross margin assumption)
2. What is LaunchDarkly's NRR in 2023 and 2024? (Flags Statsig and PostHog-driven churn before assuming 110-115% baseline)
3. What percentage of LaunchDarkly ARR sits at sub-$20K ACV? (Quantifies PostHog open-source erosion exposure)
4. How many of the 600-1,000 overlap accounts have a single executive with authority over both Pendo and LD spend? (Tests whether dual-buyer consolidation can happen at scale without a CTO mandate)
5. What is LaunchDarkly's cloud infrastructure cost as a percentage of revenue? (99.999% SLA is a material gross margin risk requiring AWS/GCP billing data in diligence)
6. What is Statsig's current enterprise ACV and retention rate? (Sets the competitive pricing ceiling for premium positioning)
7. At what MAC volume do cross-client behavioral benchmarks become a distinct, monetizable data product? (Determines when the 7,000+ customer dataset justifies a fourth pricing tier)

**Sources**

- [Amplitude 10-K FY2024](https://investors.amplitude.com) - gross margin benchmarks and revenue growth comparables for SaaS pricing calibration
- [LaunchDarkly Pricing Page](https://launchdarkly.com/pricing/) - MAC-based pricing structure and tier reference; marketing content, treat as directional
- [Hidden Revenue Leaks](https://www.linkedin.com/pulse/hidden-revenue-leaks-test-your-assumptions-sean-o-neill/) - assumption-testing discipline applied to pricing floor and willingness-to-pay gates
- Prior module outputs (Competitive Landscape, Gap Analysis, Value Stack, Moat Deep Dive) - ACV benchmarks, DIY build costs, NRR estimates, and overlap account figures used as direct inputs
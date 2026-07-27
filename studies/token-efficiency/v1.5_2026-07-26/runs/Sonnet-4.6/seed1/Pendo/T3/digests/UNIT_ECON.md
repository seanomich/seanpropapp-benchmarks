**VALUE CREATION**
- Priya Sharma: 2 enterprise renewals lost post-uncontrolled rollout → single incident eliminates $150-300K ARR
- 500-customer enterprise SaaS at 5-8% churn: 1 prevented churn event/quarter = $600K-1.2M retained revenue annually
- Tom Weiss: 0.5 day/release saved for PMs across 4 tools; 20+ releases/quarter → 40 engineer-days recaptured/year per team
- **DECISION:** Value skews VP Eng buyer (churn prevention) over CPO buyer (adoption measurement); pricing mechanic must address this tension

**COST TO SERVE**
- Cloud infra: 12-18% rev; Support+CSM: 8-12%; R&D: 15-20% incremental ($10-20M cumulative, 12-24mo); Third-party (egress/CDN/Snowflake): 3-5%
- **Gross margin target: 68-74%** (below SaaS typical 75-85% due to infra intensity); AWS/Azure terms shift ±3-5pp

**PRICING MECHANIC — DECISIONS**
- **Abandon** seat + MAU metrics
- **Adopt** Monthly Active Contexts (MAC): unique user-flag evaluation events/month covering Pendo behavioral + LaunchDarkly flag resolution
- Structure: flat annual fee + base MAC allocation (e.g. 5M MACs/year mid-market) + tiered overage at declining unit cost + optional value kicker (10% ACV indexed to customer-defined adoption KPI)
- MAC counter requires identity graph → 18-30 months for competitors to replicate
- **DECISION:** 20-40% premium over buying both separately; justifiable ONLY after identity graph ships; price at parity before

**PRICING TABLE (Mid-Market / Enterprise)**
- Statsig: free-$50K / $50-150K | Amplitude: $50-100K / $150-300K | Optimizely: $60-150K / $150-400K
- LaunchDarkly alone: $30-80K / $80-200K | Pendo alone: $40-100K / $100-250K
- **Pendo+LD proposed: $100-180K / $200-500K**

**SCENARIOS (Y1 incremental bundled ARR; baseline combined ARR $150-250M)**
- Conservative: 10 customers × $90K = $900K (no identity graph, MSP co-sell only)
- Base: 25 × $130K = $3.25M (connected dashboard live, shared-customer cross-sell)
- Optimistic: 50 × $175K = $8.75M (identity graph live, CPO+VP Eng co-buy validated)
- **DECISION:** Return case = compounding NRR 110-120% over 3-5 years, not Y1 sales; consistent with exit thesis ($400M+ ARR at 10-14x vs. $150-250M at 6-8x)

**MIGRATION — DECISIONS**
- No forced migration Y1; MAC offered as upgrade at 15-25% premium over Pendo-only contract
- Existing LD seat contracts protected through renewal; convert at renewal with guaranteed Y1 price cap
- Sequence: shared customers first (est 200-400 accounts confirmed overlap), then broader base
- Single invoice + single renewal date = **Day 1 non-negotiable** (confirmed Gap Analysis)
- **Flagged risk:** CPO + VP Eng on separate renewal timelines; joint alignment requires sales-ops redesign
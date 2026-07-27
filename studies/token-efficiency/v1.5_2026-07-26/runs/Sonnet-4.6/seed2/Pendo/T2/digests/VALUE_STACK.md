**VALUE STACK DIGEST**

**Layer ARR / Cost Estimates (24-mo Verdict)**
- Enterprise Buyer: $60–600K ARR per org — Holds
- Internal IT/DIY: $2–4M sunk cost per large enterprise / 3 yrs — Loser (AI lowers rebuild cost; mid-market DIY threat within 12 months)
- Product Analytics/NPS: Pendo est $170–200M ARR; Amplitude est $300M+ ARR — Holds
- Feature Management: LaunchDarkly est $150–200M ARR; Harness/Split est $80–120M ARR — Pressure
- Integrated AI-native (Statsig): est $50–100M ARR, growing rapidly — **Winner**
- Cloud infra (AWS AppConfig, GCP): bundled — Rising threat for teams <50 engineers

**Strategic Decisions (treat as fixed)**
- Pendo current position: System of Context (analytics + in-app guidance); no native release control
- LaunchDarkly acquisition thesis: own release control + measurement simultaneously = Vertical SaaS with Real Moats
- Thesis is contingent on shipping shared event schema; without it = two Focused Applications on one invoice
- Integration velocity = single variable separating Holds from Loser
- 12–18 month buffer from LaunchDarkly SDK switching cost + overlapping enterprise accounts
- Month 24 without shared data model: mid-market value prop = pricing only; collapses at renewal
- Rising demand (Jevons Paradox) flows to Statsig, not combined entity, absent integration

**Defensible vs. Commoditizing**
- Commoditizing: binary flag logic (4–8 weeks AI rebuild), adoption dashboards (1 sprint), % rollout (Unleash/GrowthBook free)
- Defensible: 30+ SDKs with consistent edge-case semantics; sub-100ms streaming at enterprise scale; SOC 2 audit trails; cross-client behavioral benchmarks; flag-state dimension as proprietary JOIN key in shared event schema

**Three Required Investments (surplus capture)**
1. Cross-client feature adoption benchmarks — proprietary data asset, unreplicable without installed-base scale
2. Flag-to-analytics JOIN in shared event schema — architectural switching cost
3. Compliance audit trail for FinTech/regulated SaaS — converts feature to system of record

Without all three, rising demand benefits Statsig more than Pendo.
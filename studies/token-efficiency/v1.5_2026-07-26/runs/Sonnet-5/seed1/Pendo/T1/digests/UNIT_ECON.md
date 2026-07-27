**UNIT ECONOMICS DIGEST — Pendo/LaunchDarkly**

**Value Creation**
- Indicative, not customer-validated. Mid-market SaaS (50-100 releases/qtr): rollback incidents ↓ est 20-30%; impact analysis days→hours if flag+usage data joined.
- $500K ARR-scale org: est $150K-300K/yr spent on firefighting/manual analysis; closing 1/3 exceeds combined tool cost.
- Moat Deep Dive: durable driver = cross-account benchmarking data (Cornered Resource, 3/5), NOT flag toggle (DIY-replicable in 4-8wk).

**Cost to Serve** (indicative/public-info only; no disclosed COGS/margin either co.)
- Infra: LD edge flag delivery = largest incremental cost (enterprise SLAs).
- Support: LD enterprise (100+ SDK, high-touch) vs Pendo self-serve mid-market = unusual GTM cost mix.
- Data: unified event stream NOT built (cut from v1 per Gap Analysis) — cost to serve = two pipelines today.
- Compliance: SOC2/GDPR/CCPA kept separate per product; caps "one platform" story.

**Pricing Mechanic (DECISION)**
- Recommend: blended MAU + flag-evaluation/MTU metric, one tiered contract.
- Benchmarking/compliance = distinct premium tier (Very Low DIY risk); basic toggling priced near Statsig/OSS.
- Caveat: blended metric = the unified stream, 12-18mo out. Until shipped, keep two line items, one invoice.

**Pricing Comparators**: LaunchDarkly custom enterprise est $50K-150K/yr; Statsig usage-based/free-tier (<12mo pressure); Optimizely premium/complex; OSS (Flagsmith/Unleash/GrowthBook) near-zero, caps pricing. Pendo standalone MAU-tiered.
**Position (DECISION)**: parity-to-modest-premium on core (≤Statsig); premium only on benchmarking/compliance.

**Scenarios (Year 1 incremental cross-sell ARR only)**
| | Deal | 10 | 25 | 50 |
|Conservative|$35K|$350K|$875K|$1.75M|
|Base|$55K|$550K|$1.375M|$2.75M|
|Optimistic|$80K|$800K|$2.0M|$4.0M|
Base tracks $150-250M/24mo run-rate (Elevator Pitches).

**Migration (DECISION)**: No seat→usage migration (Pendo=MAU, LD=MTU already). Two-metric→one-metric migration only when unified stream ships; grandfather renewal pricing 1 full cycle; then cohort-by-cohort (dual-renewal mid-market first), 12mo price protection.
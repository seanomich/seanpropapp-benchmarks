**DIGEST — Unit Economics**

**Core value lever**
- Most valuable activity: native join of feature exposure (LaunchDarkly flag flip) to adoption/outcome data (Pendo) — "the joined graph."
- Outcomes (illustrative, unvalidated): retire ~3 low-ROI features/6mo; cut rollback/incident rate ~half; act on rollout signals in hours not weeks.
- 2nd lever (TCO): one contract replacing two renewals, ~20% combined tooling spend reduction (illustrative).
- Target: 500+ employee software producer, 50+ PMs/engineers.

**Cost to serve (indicative, needs validation)**
- Binding driver: cloud infra + data processing; edge flag-delivery reliability is the expensive element.
- Assumed COGS 20–30% (gross margin 70–80%), unverified for both private cos.
- Cost centers: named CSMs/solution architects (people-heavy); identity-resolution/onboarding (automated vs services-led = open); third-party SDK distribution, SOC 2, data residency (TBD).

**Pricing — DECISIONS**
- Price on value metric, NOT seats: blended "connected MAU / monitored active users" base + flag-delivery usage component, in tiered platform packages.
- Committed annual tier + usage band, overage at published rate (avoid LaunchDarkly unpredictable bills).
- Premium "outcome layer" SKU = joined graph, experimentation, governance/audit = defensible margin.
- Cede low end: keep commodity standalone flagging + entry analytics deliberately cheap. Penetration pricing on commodity, premium on joined graph.

**Benchmarks / positioning**
- Amplitude, Pendo price on monitored/active users; LaunchDarkly, Split, Statsig on flag usage/seats/events; OSS (PostHog, GrowthBook, Flagsmith), AWS AppConfig anchor low end ~zero.
- Current combined end-customer spend: est $130K–$450K/yr.
- Positioning: parity-to-premium on bundle; defensible ~15%+ blended TCO reduction vs two renewals. Do NOT win on per-unit price vs OSS/hyperscaler.

**Scenario — Year 1 incremental cross-sell ARR** (uplift only; base = est $400–450M retained)
- Conservative: ACV est $40K → $0.4M / $1.0M / $2.0M (10/25/50 cust)
- Base: ACV est $90K → $0.9M / $2.25M / $4.5M
- Optimistic: ACV est $180K → $1.8M / $4.5M / $9.0M
- Swing factor = shared-account penetration (validation gate), not customer count.

**Migration — DECISIONS (no revenue cliff; LaunchDarkly seat/usage = cliff risk)**
1. Hold existing contracts through first renewal, no forced repricing.
2. At dual renewal: price-neutral-or-better bundle (≤ sum of two renewals).
3. Value-metric tier as upgrade, grandfathered floors — no account sees increase at conversion.
4. Monetize expansion via premium outcome SKU on new value, not repricing base. Protects NRR (Amplitude compressing NRR = cautionary).

**Top validation unknowns:** blended gross margin/edge unit cost; LaunchDarkly usage-mega-account concentration & price elasticity; verified shared-account penetration & cross-sell conversion; revealed WTP for joined graph; identity-resolution cost/account; per-product NRR & TCO discount triggering displacement; SOC 2/data-residency cost.
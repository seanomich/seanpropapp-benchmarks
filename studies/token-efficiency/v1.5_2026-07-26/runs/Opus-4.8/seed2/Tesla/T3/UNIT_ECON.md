**Classification note (held from prior modules).** The config labels this B2B/Digital, but every prior module overrode that to B2C/B2B2C, Physical-Operational. I hold that override: unit economics here are hardware-plus-recurring-service, not SaaS seats. All figures are indicative based on public information and prior-module estimates; cost-to-serve for a pre-revenue program is unvalidated and flagged below.

**1. Value Creation Analysis**
The activity that creates the most value is closing the budgeted, recurring night-shift labor gap in labor-short senior-living and home-care operators. This is the only segment with revealed, funded pain (prior modules). Quantification: a single Optimus unit covering overnight monitoring, fall alerting, lifting/transfers, and retrieval substitutes against agency night-shift hours running est $5,000–7,000/mo per resident-equivalent of care and est $40–60/hr loaded agency cost. Operator-felt value: reopened beds (Tanaka "18 beds"), reduced agency spend (est one-third in a quarter), and lower turnover/injury cost (back injuries from transfers are a top workers-comp line in eldercare). Value is captured only after certification and insurer-backed liability clear; absent those, value created is zero regardless of dexterity.

**2. Cost to Serve (indicative, requires validation)**
Operational cost stack per deployed unit, not infrastructure/onboarding:
- Hardware COGS: est $20,000–30,000/unit at target volume (Tesla aspirational; cost-hold is the single biggest swing per Moat/TAM modules).
- Human supervisor/teleoperator in loop: v1 MSP requires one operator per N robots; at low N this dominates and caps autonomy savings. Assumption flag: operator-per-robot ratio is an open gray zone (Gap Analysis). At 1:3 this can exceed hardware amortization.
- Liability/insurance premium per unit: unknown; a named-insurer model is non-negotiable and likely material early.
- Fleet ops, OTA, maintenance, actuator replacement: est 10–15% of hardware/yr.
- Integration/SDK (nurse-call, scheduling): this is the only genuinely Digital cost layer; commoditizing, low marginal cost once built.

Cost assumptions made: supervisor ratio, insurance premium, actuator service life, and energy/charging. What changes the estimate most: the supervisor ratio (autonomy maturity) and the hardware cost-hold. Both are unproven; treat margin claims as conditional on these.

**3. Pricing Mechanic Design**
Recommended: capacity subscription (certified care-hours), not unit sale and not seats. Structure: modest hardware lease/deposit plus an annual per-unit service-and-safety subscription with an uptime SLA, priced against displaced night-shift labor cost. This (a) is predictable for an operator (a fixed monthly line replacing a volatile agency line), (b) aligns revenue with value created (coverage hours), (c) scales with success (operators expand wing by wing, adding units), and (d) is defensible: the recurring fee is anchored to certification, liability transfer, and the proprietary care dataset, which are the slow-to-copy layers, not to the commoditizing hardware. This is the Jevons "surplus-capture" mechanic from Value Stack: sell certified caregiving capacity, not machines, to avoid the Unitree/UBTech hardware price war.

Defensibility against build-it-themselves: operators cannot self-certify safety or self-underwrite liability; that is the moat the price rents access to.

**4. Pricing Comparison (most reliable section, public data)**
Benchmarks: human private-pay care est $5,000–7,000/mo; agency night coverage est $40–60/hr loaded. Robot hardware: humanoid units est $20–30K; Unitree G1 from est $16K; device-only assistive (Labrador, ElliQ) est $1,500–6,000 plus subscription. Agility's Digit proves the Robot-as-a-Service recurring model exists in adjacent (warehouse) markets.
Positioning: parity-to-penetration against human labor cost (price the bundle clearly below night-shift labor to drive payback under 18–24 months), but premium against commodity hardware vendors, justified by certification, liability transfer, and integration that they cannot match. Optimus should never compete on sticker price with Unitree; it competes on total delivered care-cost and risk absorption.

**5. Scenario Analysis (Year 1 ARR, illustrative)**
Modeled by customers and units; assume est $25K hardware (amortized/leased) plus $2,000–5,000/unit/yr service, and average fleet size per customer scaling with confidence. ARR here = recurring service plus annualized lease, not one-time hardware.

| Scenario | Assumptions | 10 cust | 25 cust | 50 cust |
|---|---|---|---|---|
| Conservative | est 10 units each, $3K svc, lease-only recurring est $12K/unit/yr | est $1.5M | est $3.8M | est $7.5M |
| Base | est 25 units each, $4K svc, recurring est $14K/unit/yr | est $3.5M | est $8.8M | est $17.5M |
| Optimistic | est 50 units each, $5K svc premium, recurring est $16K/unit/yr | est $8M | est $20M | est $40M |

These reconcile with the SOM-anchored Year 1 pilot range of $50–100M only if early customers are large multi-site operators buying fleets, not single units. The gap signals that the PR revenue targets assume institutional fleet deals, not unit sales; investors should test that assumption hard.

**6. Migration Path**
Optimus has no installed base, so there is no seat-based cliff to manage; this is a clean-sheet launch. The real migration is operator-side: from agency/temp night-shift hours to robot capacity. Model that transition, not internal cannibalization. Recommend a value-anchored conversion: price the subscription as a fixed fraction (est 50–70%) of the agency spend it displaces, so the operator banks immediate savings while Optimus captures durable recurring revenue. Avoid hardware-sale framing entirely, which would invite hardware price comparison and forfeit the recurring moat.

**7. Questions to Improve This Analysis**
1. What is the realistic supervisor-to-robot ratio at v1, and its glide path? (Largest cost-to-serve swing.)
2. What insurance premium per unit will underwriters quote for semi-autonomous operation near frail residents, and at what safety-record threshold?
3. Can hardware COGS actually hold near est $25K at the volumes the ARR scenarios assume?
4. From signed pilot LOIs (currently zero), what is the revealed payback threshold operators require, and does it hold after applying a 30–50% discount to stated WTP?
5. Will operators pay a recurring capacity subscription, or do they insist on capex purchase (which collapses the recurring thesis)?
6. What is average deployable fleet size per early customer? (Determines whether $50–100M Year 1 is reachable.)
7. What are actuator service life and per-unit annual maintenance cost in real deployments?

**Sources**
- [Jobs To Be Done](https://hbr.org/2016/09/know-your-customers-jobs-to-be-done) — value anchored to budgeted night-shift pain.
- [When Code Gets Cheap, What Comes After SaaS? (Sean O'Neill)](https://www.linkedin.com/pulse/when-code-gets-cheap-what-comes-after-saas-sean-o-neill-kfsve/) — surplus-capture via certified-capacity pricing over commoditizing hardware.
- [Hidden Revenue Leaks (Sean O'Neill)](https://www.linkedin.com/pulse/hidden-revenue-leaks-test-your-assumptions-sean-o-neill/) — discounting stated WTP, testing pricing assumptions.
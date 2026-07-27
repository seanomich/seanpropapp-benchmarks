**Classification note:** Config tags this B2B / Digital, but every prior module overrode to B2B2C / Physical-Operational (manufactured hardware plus recurring care subscription). I follow that override: unit economics below are operational (cost-per-unit-deployed, utilization, payback against the agency-labor line), not SaaS seat metrics. All figures are indicative based on public information; Optimus has zero attributable revenue or cost disclosure in Tesla's 10-K, so cost-to-serve is a structured estimate requiring validation, while pricing comparisons rest on public competitor data and are more reliable.

**1. Value Creation Analysis**
The activity that creates the most value is displacing premium agency and overtime labor on bounded, non-clinical tasks (fetching, supervised transfers, night checks, fall monitoring). The quantifiable outcome is a per-bed labor-cost reduction measured against an existing budget line. Indicative: agency labor runs $25–35/hr; if one supervised unit absorbs even 20% of non-clinical hours across a wing (the offload threshold from the Discovery plan), an operator covering est 3,000–4,000 agency hours/year/wing at $30 blended could reclaim est $18K–24K/wing/year in labor, plus harder-to-quantify reductions in fall-incident claims, caregiver injury, and turnover. Value is realized only where the unit beats the agency line on documented payback, not on stated desirability.

**2. Cost to Serve (indicative; flag-heavy)**
Per-unit-deployed cost elements, annualized:
- **Hardware amortization:** est $20–30K unit (Tesla target, unverified) over a 4–5 year life = est $4–7K/yr. ASSUMPTION: Tesla hits its own cost target; if unit stays above $50K, economics break.
- **Fleet management, OTA, compute/telemetry:** est $3–5K/yr. ASSUMPTION: leverages Tesla's existing autonomy/cloud stack at marginal cost.
- **Maintenance, actuator wear, spares, on-site service:** est $3–6K/yr. Frail-environment duty cycle is unknown; biggest physical-cost wildcard.
- **Liability/underwriting:** est $5–15K/yr/unit in early deployments where Tesla self-indemnifies (per Gap Analysis). This is the single largest and least-known cost; actuarial validation does not yet exist. HIGHEST-RISK ESTIMATE.
- **Certification, clinical-safety attestation, integration:** largely fixed/amortized across the fleet, not per-unit; front-loaded capex.
Indicative loaded cost-to-serve: est $15–33K/unit/year. What changes it most: real unit BOM cost, incident/claims experience feeding underwriting price, and maintenance duty cycle near residents. All three require pilot data.

**3. Pricing Mechanic Design**
Recommend a **subscription per resident-hour of assistance-capacity**, bundling hardware, fleet management, certification, underwriting, and updates into one predictable per-wing or per-facility fee (the Future Press Release figure: est $40–80K/facility/year). Why this mechanic:
- **Understandable/predictable:** operators already budget in labor-hours; capacity-hours map directly to the agency line they are displacing.
- **Value-aligned, not seat-based:** revenue scales with care-hours delivered, not units shipped, so Tesla earns more as utilization (and operator benefit) rises.
- **Scales with success:** higher utilization and added wings expand spend without a new procurement cycle.
- **Defensible against vendor and DIY:** the price covers certification plus underwriting plus EHR/nurse-call integration, none of which a commodity Unitree humanoid carries. DIY (buying bare hardware) means the operator becomes a robotics manufacturer and self-insurer, an unacceptable liability transfer onto the Chief Clinical Officer's signature. The subscription is effectively "certified, indemnified capacity," which is the moat layer, not the robot.
This also removes the CFO capex objection (no $20–30K balance-sheet line) and absorbs residual-value risk.

**4. Pricing Comparison**
Positioning: **premium on a per-unit basis, parity-to-discount on a per-outcome (labor-hour) basis.** Public benchmarks: ElliQ est $250 setup + $40–60/mo (non-physical companion); Labrador Retriever est $1,500 + monthly (single-task cart); human agency labor $25–35/hr (the real incumbent); Agility Digit sold robots-as-a-service for warehouse use (undisclosed, but RaaS precedent). Against companion devices and carts, Optimus Care is an order of magnitude more expensive, justified by physical labor substitution they cannot perform. Against agency labor, the mechanic must price below the displaced hourly cost to win, so it positions as a discount-to-incumbent on the metric that funds it. Net: premium versus care-tech point solutions, penetration versus human labor. Avoid anchoring on commodity hardware price (the Unitree trap from the Positioning module).

**5. Scenario Analysis (Year 1 ARR, indicative)**
Modeled by facilities at est $40–80K/facility/year. Conservative assumes price-sensitive operators and discounted pilots; Optimistic assumes premium full-bundle pricing.

| Scenario | Price/facility/yr | 10 customers | 25 customers | 50 customers |
|---|---|---|---|---|
| Conservative | est $30K (pilot discount) | est $0.3M | est $0.75M | est $1.5M |
| Base case | est $55K | est $0.55M | est $1.4M | est $2.75M |
| Optimistic | est $80K | est $0.8M | est $2.0M | est $4.0M |

These reconcile with the Future Press Release Year 1 ceiling (<$10M) and SOM (est $50–200M, reached only at hundreds of facilities over multiple years). Year 1 is pilot-scale by construction; utilization and conversion, not customer count, gate revenue.

**6. Migration Path**
Optimus has no live seat-based or any commercial pricing today (Row A is internal R&D), so there is **no installed base to migrate and no revenue cliff risk.** This is greenfield: launch directly on the capacity-subscription model. The relevant transition is the operator's, not Tesla's, switching spend from the agency-labor line to the subscription. De-risk it with a paid 8–12 week single-wing pilot (per Discovery plan) priced at the Conservative tier, then step pilots up to Base-case pricing on multi-wing rollout, using documented payback as the conversion lever. If a flat hardware-sale SKU is ever floated, avoid it: it reverts Tesla to the commoditizing hardware layer and forfeits the recurring, moat-bearing revenue.

**7. Questions to Improve This Analysis**
1. What is the true loaded BOM and target unit cost for a care-variant Optimus, and at what volume? (Resets the entire cost-to-serve and SAM.)
2. What incident/claims experience will underwriters require to price liability, and what is the early per-unit insurance cost before that data exists? (Largest unknown cost.)
3. What is the realistic maintenance duty cycle and uptime in a 24/7 frail-resident environment? (Drives service cost and effective utilization.)
4. What blended agency/overtime rate and non-clinical-hour volume do target operators actually carry, from their own books? (Sets the willingness-to-pay ceiling.)
5. What capacity-hours can one supervised unit reliably deliver per week at acceptable safety? (The denominator for per-resident-hour pricing.)
6. Will operators commit to per-resident-hour subscription versus demanding a capped fixed fee, and at what price do signed paid-pilot LOIs convert?
7. What certification/integration fixed cost must be amortized, and across how many units before per-unit economics turn positive?

Sources:
- [Tesla 10-K (2024)](https://www.sec.gov/cgi-bin/browse-edgar?action=getcompany&CIK=0001318605&type=10-K) - confirms no attributable Optimus economics; cost-to-serve is estimate, not disclosure
- [Intuition Robotics / ElliQ](https://elliq.com) and [Labrador Systems](https://labradorsystems.com) - published care-tech pricing benchmarks
- [Agility Robotics / Digit](https://www.agilityrobotics.com) - robots-as-a-service pricing precedent
- [OECD Health Statistics](https://www.oecd.org/health/health-data.htm) - agency-labor cost baseline for value-creation math
- When Code Gets Cheap, What Comes After SaaS? (Sean O'Neill): https://www.linkedin.com/pulse/when-code-gets-cheap-what-comes-after-saas-sean-o-neill-kfsve/ - pricing the moat layer above commoditizing hardware
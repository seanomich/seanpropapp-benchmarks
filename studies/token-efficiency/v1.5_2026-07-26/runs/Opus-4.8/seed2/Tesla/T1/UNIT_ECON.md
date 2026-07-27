**Classification note (binding):** Every prior module overrode the configured B2B/Digital tags to B2C/B2B2C, Physical-Operational, Hardware + Robotics-as-a-Service (RaaS). I follow that here. Metrics are operational (caregiver-hours offset, cost per deployed unit, RaaS recurring revenue per facility), not SaaS seats/ARR. All figures are indicative based on public information and prior-module context; no shipping product exists as of early 2026, so cost-to-serve is modeled, not observed.

**1. Value Creation Analysis**
The value-creating activity is caregiver-hour substitution in supervised facility settings, plus an auditable safety record that de-risks liability. Prior modules anchor the offset at 12-18 caregiver-hours/week per resident floor against loaded aide cost of $25-35/hr (agency night cover est $32/hr). Quantified ceiling per unit: 15 hrs/wk x $30/hr x 52 = est $23,400/year of gross labor displaced per floor served, before teleop overhead and supervision. Secondary value: reduced lifting/transfer injury liability (Olsen/Tanaka quotes flagged this, unproven) and 24/7 auditable coverage that staffing agencies cannot guarantee. The value ceiling is labor displaced, NOT the est $15K device sticker. This is the entire investable thesis; if the offset does not beat loaded cost net of teleop, value collapses with no household or payer fallback.

**2. Cost to Serve**
Indicative cost elements per deployed unit (validation required):
- Hardware/BOM amortization: floated price est $20-30K at scale; effective target est $15K assumes Tesla cost curve that is unrealized. **Assumption: BOM falls to permit est $15K effective without margin collapse.**
- Teleoperation/supervision labor: the hidden killer. If units remain teleop-dependent, a remote operator covering even 1:3 units at est $15-20/hr erodes the arbitrage directly. **Assumption: supervision ratio improves over pilot; flag as primary cost-to-serve risk.**
- Field service, maintenance, spares, insurance: physical fleet costs, est 10-15% of hardware value/year.
- Certification and audit (ISO 13482, IEC 60601): multi-year fixed cost, est $1-3B replication estimate spread across fleet; per-unit small at scale, enormous pre-scale.
- Integration (nurse-call/EHR), fleet dashboard, SLA ops: software/cloud, modest marginal cost once built.
What would change the estimate most: the teleop supervision ratio and the realized BOM. Both are unknown and both can independently break unit economics.

**3. Pricing Mechanic Design**
Recommended: **RaaS with an outcome-indexed recurring fee, not a seat or per-robot SaaS charge.** Structure:
- Modest hardware/deployment fee (covers field setup, 8-12 week onboarding).
- Recurring monthly fee per deployed unit, tiered by guaranteed caregiver-hours offset and uptime SLA (e.g., a "covered floor" subscription priced as a fraction of displaced loaded labor).
- The fee must sit clearly below loaded aide cost per offset hour, so the operator's ROI is self-evident and predictable.
This aligns revenue with value created (hours offset), scales with customer success (more floors, more units, more offset = more revenue), and is defensible because the durable layer is the audited safety record + EHR/nurse-call integration, not the commoditizing robot. Pricing as a labor-arbitrage subscription, not a device, also resists Unitree/1X hardware undercutting.

**4. Pricing Comparison**
Benchmarks from competitive module: human aides $25-35/hr (the substitution target); ElliQ device + est $50-60/mo (companionship, no manipulation); Labrador lease est $1,500/yr (single-function fetch). Humanoid OEMs (1X, Figure, Apptronik, Agility) price industrial/logistics RaaS, not eldercare. **Positioning: premium against single-function devices, penetration against human labor.** Optimus should price meaningfully above ElliQ/Labrador (it does far more) while staying below loaded aide cost (the only buyer-relevant ceiling). It is NOT a price play against Unitree; competing on hardware price is explicitly rejected in prior modules.

**5. Scenario Analysis**
Modeled by facility customers (beachhead = premium operators), recurring RaaS revenue/facility/year, prior-module LTV band est $50K-150K. Assumes multiple units/floors per facility. Year 1 recurring revenue potential:

| Scenario | Revenue/facility/yr | 10 facilities | 25 facilities | 50 facilities |
|---|---|---|---|---|
| Conservative (price-sensitive, low units/site) | est $40K | est $0.4M | est $1.0M | est $2.0M |
| Base (competitive RaaS, moderate density) | est $90K | est $0.9M | est $2.25M | est $4.5M |
| Optimistic (premium, multi-floor, strong density) | est $150K | est $1.5M | est $3.75M | est $7.5M |

Density (units per facility) and utilization drive these more than logo count: a single 100+ bed facility deploying across multiple floors generates far more than the headline. This reconciles with prior-module Y1 SOM of est $20-80M cumulative only at low-hundreds of units, i.e., dozens of facilities at base-to-optimistic density. All scenarios are contingent on the pilot gate passing.

**6. Migration Path**
Optimus has no existing eldercare seat-based pricing to migrate (no shipping product), so there is no revenue cliff to manage in eldercare. The relevant transition is portfolio: repurposing from industrial/internal use. For pilots, avoid a hardware-sale anchor that frames Optimus as a capex device competing on sticker against Unitree. Lead with RaaS from day one so the reference point is labor cost, not device cost. If early pilots are sold as fixed-fee paid pilots (per Discovery Plan), structure them to convert into the outcome-indexed RaaS subscription on the same per-floor unit, preserving the value narrative.

**7. Questions to Improve This Analysis**
1. What is the realized teleoperation supervision ratio (operators per deployed unit), and at what ratio does the labor arbitrage survive net of supervision cost?
2. What is the credible BOM/effective price trajectory, and does est $15K hold without gross-margin collapse?
3. Will premium operators sign paid pilots committing to a per-floor recurring fee indexed to offset hours (revealed WTP, not stated)?
4. What recurring price per offset-hour clears the CNO veto while still beating loaded aide cost for the operator?
5. What are total certification + audit costs (ISO 13482, IEC 60601) and timeline, and how do they amortize across the realistic Year 1-2 fleet?
6. What field-service, insurance, and spares cost per unit/year should we assume for the physical fleet?
7. Is there any payer/LTC-insurer reimbursement signal (especially Japan) that would raise the willingness-to-pay ceiling above operator labor budgets?

**Sources**
Grouped by section informed.
- Prior module digests (Positioning, Market Sizing, ICP, JTBD, Competitive Landscape, Value Stack, Moat) - all figures for offset hours, loaded aide cost, pricing bands, LTV, and certification — informed sections 1-7.
- [Robotics-as-a-Service model overview](https://en.wikipedia.org/wiki/Robotics_as_a_service) - structure for sections 3 and 6.
- [Jobs To Be Done](https://hbr.org/2016/09/know-your-customers-jobs-to-be-done) - value-creation framing, section 1.
- [Sean O'Neill, Leaders must Walk the Value Chain](https://www.linkedin.com/pulse/leaders-must-walk-value-chain-sean-o-neill/) - cost-to-serve / direct-observation framing, section 2.
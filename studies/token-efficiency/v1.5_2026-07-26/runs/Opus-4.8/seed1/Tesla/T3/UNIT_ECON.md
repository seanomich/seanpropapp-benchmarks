**Value Creation Analysis**

The single activity that creates the most value is certified safe lifting and fall recovery, because it is the only job no affordable incumbent performs and the only one tied to a large, funded cost line. The quantified wedge (carried from prior modules): a successful unit lets a family or operator defer or avoid live-in care at $80,000–120,000/yr (Genworth), or reduce loaded aide hours at $25–40/hr. For an operator, one supervised unit covering even 0.3–0.5 of a CNA shift across nights offsets est $25,000–45,000/yr in agency labor plus reduced fall-injury liability claims. The monitoring/companionship layer creates almost no incremental value (commoditized below $2,000) and must not anchor pricing. Value is therefore "labor-hours displaced + placement deferred + injury claims avoided," not seats or software usage.

**Cost to Serve** (indicative, based on public information; private BOM not disclosed)

For a hardware-plus-service model the cost stack is operational, not SaaS:
- **Unit hardware/BOM:** target sub-est $40k at scale; plausibly six-figure pre-scale. *Assumption: Tesla mfg cost lineage transfers; unverified for a low-volume humanoid.*
- **Liability insurance / underwriting:** likely the largest recurring cost and currently unpriceable. *Assumption: insurers will quote supervised use; if they refuse, cost is effectively infinite.*
- **Remote supervision / tele-op labor:** v1 is tele-op-assisted, so a human operator is partly in the loop. Even at 1:5 supervisor-to-unit ratio, this is a real per-unit labor line, est $8,000–15,000/yr/unit, eroding the "owned labor" thesis.
- **Maintenance, spares, battery, connectivity, fleet telemetry/cloud:** est $3,000–6,000/yr/unit.
- **Certification/regulatory amortization and field service:** front-loaded, lumpy.

What moves the estimate most: achieved BOM, the supervision ratio (the swing variable in whether unit economics ever work), and the insurance premium. All three require validation; treat cost-to-serve as a range, not a number.

**Pricing Mechanic Design**

Given supervised v1 and an undefined cost floor, do **not** sell a one-time consumer unit yet. Price as **Robot-as-a-Service (RaaS): an all-in annual subscription per deployed unit, $30,000–60,000/yr**, bundling hardware lease, supervision, insurance, maintenance, and software updates. This mechanic is: (a) predictable (one number per unit per year, like a contract aide); (b) value-aligned (priced as a fraction of the $80–120k labor it displaces, not per seat); (c) success-scaling (tiered by hours-covered or units-per-facility, so revenue rises as the fleet absorbs more shifts); and (d) defensible against build-it-yourself because the moat being rented is the certification and liability wrapper, which a customer cannot self-assemble. A later **owned-unit + monitoring subscription** consumer SKU (sub-$30k hardware + est $50–100/mo) is the v3 model, gated on unsupervised certification.

**Pricing Comparison**

Against the benchmark set (verbatim from competitive module): home-care aides $25–40/hr ($50–90k/yr loaded for meaningful coverage); ElliQ est $250 + $30–60/mo; Labrador est $1,500 + monthly; PERS $20–50/mo; Unitree humanoids sub-$20k (uncertified). RaaS at $30–60k/yr is **penetration pricing against human labor** (cheaper than continuous live-in care) but **steep premium against every shipping robot**, none of which lift. Positioning: priced as cheaper-than-human, not cheaper-than-robot. The honest risk: at $30–60k/yr a supervised, partial-coverage unit may not beat the loaded hourly cost of an aide for the hours it actually covers; that is the viability question the pilots must answer.

**Scenario Analysis** (Year 1, indicative; "customers" = operator pilot accounts, ~1–3 units each)

Modeled on RaaS annual contract value, since consumer one-time sales are pre-certification.

| Scenario | Price/unit/yr | Units/customer | 10 cust | 25 cust | 50 cust |
|---|---|---|---|---|---|
| Conservative | $30k | 1 | $0.3M | $0.75M | $1.5M |
| Base | $45k | 2 | $0.9M | $2.25M | $4.5M |
| Optimistic | $60k | 3 | $1.8M | $4.5M | $9.0M |

Note: these are pilot/early-deployment revenues, not validated recurring ARR. Realistically Year 1 lands in the Conservative-to-low-Base range given certification gating; 50 paying operator accounts in Year 1 is aggressive. Net contribution is likely negative after supervision and insurance until the supervisor ratio improves. Treat the table as contract-value capacity, not profit.

**Migration Path**

Optimus has **no installed base and no seat-based pricing today**, so there is no revenue cliff to manage. The relevant migration is the **future** transition from RaaS (operators, supervised) to owned-unit consumer sales: avoid cannibalizing the recurring stream by keeping insurance, supervision, and fleet-software as a mandatory ongoing subscription even after hardware is sold, so the high-margin certified-trust layer remains recurring while hardware shifts to one-time. For early operator pilots, structure contracts as convertible: pilot fees credit toward multi-year fleet agreements, preventing a "pilot ends, revenue resets" gap.

**Questions to Improve This Analysis**

1. What is the actual or projected BOM per unit at 1k, 10k, and 100k annual volume, and what is the credible timeline to sub-$40k?
2. What supervisor-to-unit ratio does current dexterity require, and what is the per-unit annual cost of that human-in-the-loop labor (the swing variable in viability)?
3. Have any insurers quoted a premium (or a path to one) for supervised physical contact, and at what per-unit annual cost?
4. From paid operator pilots, what is the measured labor displacement per unit (CNA hours and dollars offset) versus the RaaS price?
5. What is revealed willingness-to-pay: do affluent adult children place refundable deposits at $20–30k, and do operators sign pilot LOIs at $30–60k/yr/unit?
6. What is the price floor implied by BOM + supervision + insurance + maintenance, and at what utilization does a unit break even?
7. For the eventual consumer SKU, what monitoring/service subscription price holds without triggering the sub-$2,000 commoditization comparison?

**Sources**
- [Genworth Cost of Care Survey](https://www.genworth.com/aging-and-you/finances/cost-of-care.html) - $80–120k/yr live-in care and aide-rate benchmarks anchoring value creation and pricing-vs-labor comparison.
- [Jobs To Be Done](https://hbr.org/2016/09/know-your-customers-jobs-to-be-done) - fall-recovery/safe-transfer as the value-creating funded job.
- Prior module context (Competitive Landscape, Gap Analysis, Value Stack) - RaaS $30–60k/yr MSP framing, competitor pricing, and BOM targets.
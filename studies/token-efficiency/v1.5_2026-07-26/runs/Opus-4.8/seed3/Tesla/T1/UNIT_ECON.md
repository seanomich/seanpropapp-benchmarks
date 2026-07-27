**Value Creation Analysis**
The most valuable activity Optimus performs for a multi-site senior-living operator is not "a robot in the building." It is the safe substitution of the marginal agency-staffed hour for non-contact lift-and-transport, plus the avoided cost of resident-handling injuries. From prior modules: agency labor runs 2-3x base wages to fill >20% vacancies, and lifting is the #1 injury source. Indicative value per deployed unit (per validated PR claims, unvalidated):
- Agency-hour displacement: if one unit displaces 2-3 contingent hours/shift at a 2-2.5x premium, that is the single largest line.
- Injury reduction: est 50% fewer recordable resident-handling injuries lowers workers-comp premiums and lost-time costs.
- Throughput/dignity: faster response (help "within a minute" vs 20-min waits) supports occupancy and family retention.
The unit of value is caregiver-hours-displaced-per-unit-per-month plus injury-claims-avoided, NOT seats or logins. This is the metric pricing must track.

**Cost to Serve (indicative, based on public information)**
Per Company Context, this is B2B2C / Physical-Operational, so cost is operational, not SaaS infrastructure. Likely elements per active unit:
- Hardware amortization: target $20K-30K/unit at scale (Musk-stated, pre-validated; care-grade durability unproven).
- Teleop supervision: the swing cost. Pilot economics are cost-plus because the supervisor:robot ratio is unproven (Gap Analysis: launchable at pilot, not yet sustainable). A 1:1 or 1:2 ratio destroys margin; 1:8+ makes it viable.
- Maintenance, actuator/battery replacement, charging energy: recurring, material for a contact-adjacent mobile machine.
- Liability/insurance reserve: Tesla owns liability and uptime guarantee, so an underwriting reserve per unit is a real cost line.
- Integration/onboarding: nurse-call/EHR connection, mapping a secured wing, staff training.
Flagged assumptions: teleop labor cost-to-serve is UNVALIDATED and is the dominant variable; hardware durability cost at care-grade is unproven; insurance reserve is unmodeled. What changes the estimate most: the achievable supervisor:robot ratio and incident/claims frequency.

**Pricing Mechanic Design**
Recommended: a capacity subscription priced per active robot-shift, benchmarked to stay below one marginal hour of agency staffing on an all-in basis, with hardware either bundled (Robot-as-a-Service) or sold separately plus a recurring autonomy/teleop/monitoring/uptime fee.
- Understandable/predictable: operators already budget in agency-hours and shifts; price in the same unit.
- Value-aligned: charge for safe physical capacity delivered (robot-shifts covered), not seats.
- Scales with success: add an outcome-linked component (a rebate or premium tier tied to documented caregiver-hours displaced and injury-rate reduction) so Tesla earns more as proven value rises.
- Defensible: bundling owned liability, fleet uptime SLA, and the cross-facility safety dataset is the moat (Moat Deep Dive: Counter-Positioning + Cornered Resource). Asset-light lift-assist incumbents (Arjo, Hoyer) cannot match it without cannibalizing; humanoid peers (1X, Figure, Unitree) lack the clinical-outcome data and liability framework. Customer "build-it-yourself" risk is near-zero here (physical-operational, not software DIY).

**Pricing Comparison**
Benchmarks (public): Labrador Retriever subscription est $1,500/yr plus lease, ships today but is a point fetch device, not a labor substitute. Unitree G1 est $16K+ as bare hardware, no care stack, no liability. Lift-assist capital (Arjo/Hoyer) is one-time $1-2B category, no labor displacement. The true competitor is agency labor itself: contingent hours at 2-3x base wage. Positioning: parity-to-slight-discount against the agency marginal hour (the buyer's mental anchor), but premium against any hardware peer because Optimus prices in liability, uptime, and outcome data that rivals cannot offer. Penetration pricing is wrong here: it signals an unproven safety product and erodes the liability-bundle value.

**Scenario Analysis (Year 1, indicative)**
Modeled by units deployed, not customer count; assume each enterprise customer takes a small pilot fleet. Pilot-stage revenue is proof, not scale (consistent with SOM $5-25M). Assume blended annual revenue per unit (subscription + amortized hardware/service): Conservative est $30K, Base est $45K, Optimistic est $70K; pilot fleet per customer: Conservative 5, Base 10, Optimistic 15 units.

| Scenario | Rev/unit/yr | Units/customer | 10 cust | 25 cust | 50 cust |
|---|---|---|---|---|---|
| Conservative | est $30K | 5 | $1.5M | $3.75M | $7.5M |
| Base | est $45K | 10 | $4.5M | $11.25M | $22.5M |
| Optimistic | est $70K | 15 | $10.5M | $26.25M | $52.5M |

These align with the $5-25M Year-1 paid-pilot band at the conservative-to-base range; optimistic assumes faster fleet expansion and premium positioning. All figures indicative; gated on clinical permission and teleop economics.

**Migration Path**
Optimus has no installed base and no current seat-based pricing (pre-commercial), so there is no revenue cliff to manage and no cannibalization of an existing Tesla service. The relevant transition is pilot-to-scale, not seat-to-value: move paid pilots (cost-plus, supervised) onto the capacity-subscription model only after milestone gates clear (validated caregiver-hours displaced/unit, sustainable supervisor:robot ratio, accepted liability framework). Grandfather pilot sites into favorable first-fleet pricing to convert proof into reference logos. If any contact-ADL or consumer-home expansion later layers on, price those as separate SKUs to avoid diluting the core capacity metric.

**Questions to Improve This Analysis**
1. What sustainable supervisor:robot ratio is achievable at care-grade reliability, and what is the resulting teleop cost per robot-shift?
2. What is the all-in fully-loaded marginal agency hour (wage premium, benefits, agency fee) in target US Sunbelt and Japanese markets, since that sets the pricing ceiling?
3. What is the care-grade hardware durability cost: actuator/battery replacement cadence and maintenance cost per unit-year?
4. What insurance/liability reserve per unit does Tesla's actuary require given non-contact scope and owned liability?
5. What is the validated caregiver-hours-displaced-per-unit-per-month from supervised pilots?
6. Will CFOs commit to a capacity subscription vs demand outright hardware purchase, and at what price point does paid-pilot conversion exceed 50%?
7. Does reimbursement (US Medicaid, Japanese LTC insurance) cover any portion, which would shift the pricing floor and willingness-to-pay materially?

Sources
- [Tesla Optimus](https://www.tesla.com/optimus) - hardware cost target $20K-30K, deployment status.
- [Labrador Systems](https://labradorsystems.com) - eldercare assistive robot subscription benchmark.
- [Unitree G1](https://www.unitree.com/g1) - low-cost humanoid hardware price reference.
- Jobs To Be Done: https://hbr.org/2016/09/know-your-customers-jobs-to-be-done - value-unit framing (caregiver-hours displaced).
- Helmer's 7 Powers: https://7powers.com - Counter-Positioning and liability-bundle defensibility.
- When Code Gets Cheap, What Comes After SaaS? (S. O'Neill): https://www.linkedin.com/pulse/when-code-gets-cheap-what-comes-after-saas-sean-o-neill-kfsve/ - value migration off hardware to data/trust layer.
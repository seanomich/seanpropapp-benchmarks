**Framing note:** prior modules (Initial Framing, Value Stack, Moat Deep Dive) corrected this initiative to Hybrid (Physical-Operational + Digital) with an institutional B2B buying office. Pure SaaS seat economics don't fit a leased/subscribed humanoid robot, so the analysis below uses hardware+subscription and capacity-unit framing rather than per-seat ARR, consistent with that correction.

**1. Value Creation Analysis**
The Gap Analysis MSP specifies supervised teleoperation fallback, not full autonomy, meaning Optimus augments rather than fully replaces a caregiver in year one. Value should be modeled as fractional FTE relief (reduced overtime/agency-fill hours, reduced lifting/transfer injuries like the Tasha Green quote, reduced fall-related incident and readmission penalties for payers), not a full $30-40K/yr FTE swap. Indicative value pools per facility: est $5-15K/yr in avoided agency/overtime spend per unit deployed, plus a harder-to-quantify but real reduction in workers' comp claims and incident-driven insurer penalties (Castellano quote references flat insurer renewal). Full 1:1 labor substitution value only holds once supervision requirements are relaxed, likely post month-24 per the Moat Deep Dive gate.

**2. Cost to Serve**
Indicative based on public information only; Tesla's 10-K discloses no Optimus unit economics, so all figures below are directional:
- Hardware amortization: Musk's aspirational $20-30K/unit is unverified marketing guidance; pilot-stage small-batch units likely cost materially more.
- Supervision/teleoperation labor: a human must backstop the robot per the MSP fallback requirement, offsetting claimed labor savings; this is the most likely underestimated cost.
- Liability/insurance: novel category, no actuarial precedent for a supervised humanoid in clinical settings, premiums unknown.
- Regulatory/clinical documentation and HL7/EHR integration: flagged Medium effort in Gap Analysis, real engineering cost even outside a medical-device pathway.
- Maintenance, repair, fleet uptime support, pilot onboarding.
Assumption that would most change this estimate: actual per-unit production cost at pilot volume and the supervision staffing ratio (1 supervisor per how many units).

**3. Pricing Mechanic Design**
A per-unit capacity subscription (hardware lease + software/outcomes layer), priced per unit per month rather than per seat, plus a variable outcomes component tied to documented incident/readmission reduction (payable to or shared with the payer/operator per the Discovery Plan's outcomes-tied assumption). This aligns revenue with actual hours of assisted mobility/monitoring delivered and with the safety/outcomes data that the Moat Deep Dive identifies as the only durable Power (Cornered Resource, Counter-Positioning score 3, others 1-2). It is defensible against DIY because scheduling/telemetry software is commoditizing (Value Stack, Code Cost Curve framing) but certified safety outcomes are not; operators cannot build a certified humanoid in-house regardless of price.

**4. Pricing Comparison**
| Comparator | Model | Indicative price | Positioning read |
|---|---|---|---|
| ElliQ (Intuition Robotics) | Device + monthly subscription | Low hundreds/mo | Optimus premium (mobility vs. stationary) |
| 1X NEO | Subscription, teleoperation-reliant | Sub-$500/mo target (aspirational) | Optimus premium if safety-certified |
| Agility Digit | Robot-as-a-Service (warehouse) | Undisclosed, RaaS precedent | Validates leasing model, not eldercare pricing |
| Home care agencies | Hourly labor | $30-40/hr (~$60-80K/yr for 24/7) | Optimus must land at or below blended labor cost |
Optimus should position as parity-to-penetration versus loaded agency labor cost, but premium versus consumer-grade robots (ElliQ, 1X), since it is selling certified capacity, not a companion device. No safety data exists yet to support premium pricing versus labor today.

**5. Scenario Analysis**
Indicative Year 1 ARR (per-unit price x customers, one unit per customer for simplicity):
| Scenario | Price/unit/yr | 10 customers | 25 customers | 50 customers |
|---|---|---|---|---|
| Conservative | $24K | $240K | $600K | $1.2M |
| Base case | $42K | $420K | $1.05M | $2.1M |
| Optimistic | $72K | $720K | $1.8M | $3.6M |
All scenarios assume single-unit pilots; multi-unit sites (likely for larger operators) would scale ARR faster but concentrate revenue and pilot risk. These figures sit inside the SOM est $0-30M (12-24mo) from Market Sizing, and depend entirely on clearing the regulatory/safety gate; zero of this is currently bookable.

**6. Migration Path**
Not directly applicable: Optimus has no existing eldercare seat-based customer base to migrate. If Tesla later shifts existing factory-floor RaaS/industrial contracts toward this capacity-unit model, existing customers should be grandfathered at current rates with the outcomes component offered as pure upside, avoiding a forced repricing event before safety data exists to justify it.

**7. Questions to Improve This Analysis**
1. What is the actual fully burdened per-unit cost at current pilot production volume (not Musk's aspirational figure)?
2. What supervision/teleoperation staffing ratio does the MSP fallback require, and what does that labor cost per unit?
3. What liability/insurance premium would underwriters quote for a supervised humanoid in a clinical/rehab setting?
4. What is operators' actual approved capital or subscription budget line for care-tech, and how price-sensitive are they between $2K and $6K/month?
5. Will any payer commit to outcomes-based reimbursement, and what specific incident/readmission threshold triggers payment?
6. What repair/downtime rate has Optimus shown on factory floors, and how would that translate into an eldercare uptime SLA cost?
7. Would operators prefer a lease/RaaS structure over purchase, given no resale market exists for humanoid hardware yet?

Sources:
- [Tesla 10-K filings](https://www.sec.gov/cgi-bin/browse-edgar?action=getcompany&CIK=0001318605) - confirms no Optimus segment/unit economics disclosed, basis for treating hardware cost as unverified.
- [Agility Robotics Digit RaaS](https://agilityrobotics.com/) - robot-as-a-service pricing precedent referenced in comparison.
- Build vs Buy: https://www.linkedin.com/pulse/build-vs-buy-make-beer-taste-better-sean-o-neill/ - basis for DIY-defensibility argument in pricing mechanic design.
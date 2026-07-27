**Value Creation Analysis**
The transactable value is labor substitution with liability transfer, not consumer convenience. For a labor-short assisted-living/skilled-nursing operator, the quantifiable outcome is dollars-per-care-hour below the agency aide rate (benchmark est $28/hr, no liability transfer) on tasks like supervised repositioning, scheduled rounds, and supply/meal transport. Secondary value: reliability (coverage independent of call-outs against >20% vacancy) and risk transfer (insured incident record that a Director of Nursing and underwriter will sign off, potentially lowering liability premiums). Quantified per facility: if Optimus Care displaces even 6-8 agency hours/day at a $6-10/hr delta, that is est $13-29k saved per robot per year, before premium reduction. The value compounds at fleet scale only if the orchestration API (nurse-call, EHR, scheduling) lets one operator scale wing to multi-site. Critically, value is gated on certification (2-4 years out); pre-certification, willingness-to-pay is unproven.

**Cost to Serve** (indicative based on public information; cost-to-serve for a pre-production unit requires validation)
Operational, not SaaS, cost stack per deployed robot:
- Hardware amortization: Unitree ships from est $16k; Agility GXO RaaS est $30k/yr. Tesla's manufacturing curve could reach est $20-30k unit cost, amortized over 3-5 years = est $4-10k/yr.
- On-site human supervision (the swing factor): 1:1 supervision destroys the model; 1:many (one supervisor per 4-8 robots) is the assumed target. Flag: supervision overhead is the single largest and least-validated cost.
- Energy, maintenance, actuator wear, spares: est $3-6k/yr.
- Insurance/co-underwriting reserve: unknown and material; pricing liability transfer requires a clean incident record that does not yet exist.
- Certification amortization, EHR integration, fleet telemetry/OTA: largely fixed/sunknown, spread across fleet.
Assumptions to refine on re-run: supervision ratio, insurance loading, certification cost per market. What changes the estimate most: supervision ratio and underwriting reserve, not chassis cost.

**Pricing Mechanic Design**
Recommend metered Robot-as-a-Service priced per certified care-hour, billed below the local agency rate, with multi-site fleet-level terms. This is understandable (a line a COO already tracks), value-aligned (revenue scales with care-hours delivered, not seats), and success-scaling (more deployed hours = more revenue). Add a risk-transfer premium tier: a higher per-hour rate that bundles the insured incident guarantee, capturing the DoN/underwriter value rather than competing purely on cost. Avoid hardware sale (commoditizes within 12-18 months against Unitree/Figure) and seat/device licensing (misaligned). Defensibility against DIY/vendor competition comes from the bundled certification + liability + orchestration layer, not the price point.

**Pricing Comparison**
Position at penetration-to-parity on the headline care-hour rate (deliberately below agency $28/hr to win the COO line), then premium on the risk-transfer tier. Competitor anchors: Agility Digit est $30k/yr RaaS (logistics, task-narrow, no care); Unitree G1 from est $16k (hardware, weak autonomy); 1X NEO est $20k or monthly (consumer home, teleoperated); ElliQ est $50-60/mo (companionship, NY reimbursement, no manipulation). None price an insured, certified institutional care-hour, so the risk-transfer tier sits in open space. Net: parity/penetration on cost, premium on liability.

**Scenario Analysis** (Year 1 ARR, indicative; customer = operator contract/fleet)
Per-customer ARR assumptions: Conservative est $200k (small supervised pilot, ~$15/care-hr, low utilization); Base est $500k (larger fleet, ~$20/hr); Optimistic est $1.2M (multi-site, premium risk-transfer pricing).

| Scenario | Per-customer ARR | 10 customers | 25 customers | 50 customers |
|---|---|---|---|---|
| Conservative | est $200k | est $2M | est $5M | est $10M |
| Base | est $500k | est $5M | est $12.5M | est $25M |
| Optimistic | est $1.2M | est $12M | est $30M | est $60M |

These bracket the prior SOM of est $0-50M sector-wide; the optimistic 50-customer case ($60M) implies category-leading share and is unrealistic in Year 1 given certification timing. Treat Conservative/Base as the credible band; all scenarios assume a cleared narrow-task certification that does not exist today, so Year 1 revenue is more plausibly pilot-scale (est $0-15M) than the table's upper rows.

**Migration Path**
Optimus has no installed care fleet and no seat-based care pricing today, so there is no existing-customer revenue cliff to manage. The relevant migration is for adjacent Tesla/Optimus hardware-sale framing: move from "buy a robot" to "meter care-hours" by offering pilot operators a hardware-credit conversion (apply any pilot capex toward RaaS hours) and grandfathered introductory care-hour rates that step up as certification and the risk-transfer tier come online. This avoids anchoring buyers on a one-time price and shifts the relationship to recurring annuity before competitors certify.

**Questions to Improve This Analysis**
1. What supervision ratio (1:1 vs 1:many) is operationally safe for the v1 narrow task, and what is the fully loaded supervisor cost per robot-hour? (Largest cost-to-serve swing.)
2. What audited per-care-hour cost can Tesla achieve at volume, including supervision, energy, maintenance, and spares, in Japan, US Sunbelt, and Germany?
3. What insurance/co-underwriting reserve will carriers require absent a clean incident record, and what care-hour rate clears it?
4. What is the local agency aide rate and vacancy level per target metro (the pricing ceiling and trigger)?
5. From 12-15 COO interviews, what care-hour price do 40%+ name as defensible, and how many convert to paid-pilot LOIs?
6. Will a Director of Nursing and underwriter pay a premium for the insured-incident tier, and how large? (Tests risk-transfer pricing power.)
7. What is the realistic certification timeline per market, and does it allow any compliant Year 1 revenue, or is all near-term revenue pre-certification scope creep?

Sources
- [Agility Robotics Digit](https://www.agilityrobotics.com) - RaaS/logistics pricing benchmark (GXO)
- [Unitree](https://www.unitree.com) - G1 humanoid entry price reference
- [1X Technologies NEO](https://www.1x.tech) - consumer-home pricing/teleoperation contrast
- [Intuition Robotics ElliQ](https://www.elliq.com) - subscription pricing and NY reimbursement precedent
- Jobs To Be Done: https://hbr.org/2016/09/know-your-customers-jobs-to-be-done - value-creation and DoN/underwriter veto framing
- When Code Gets Cheap, What Comes After SaaS? (S. O'Neill): https://www.linkedin.com/pulse/when-code-gets-cheap-what-comes-after-saas-sean-o-neill-kfsve/ - value migration from commoditizing hardware to orchestration/trust layer
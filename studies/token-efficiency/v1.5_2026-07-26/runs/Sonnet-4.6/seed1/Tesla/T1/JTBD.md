**Selected Personas for JTBD Deep Dive**

1. Regional VP Operations, Multi-Site AL (Buying Office) - controls pilot approvals and capex allocation across sites; nearest to the beachhead SOM and the labor crisis most acute in their portfolio
2. CFO, SNF/Health System (Buying Office) - holds the $100K+ capex gate; reimbursement gap and liability exposure are the primary structural deal-blockers
3. Director of Nursing (Key User) - daily workflow owner whose adoption or resistance determines whether pilots succeed operationally; highest clinical risk proximity
4. Resident Family, Premium AL (Key User) - highest ICP fit score (4); family trust veto is the most dangerous demand-side risk and the hardest to recover from once lost
5. Integration Engineer, EHR Stack (Agentic/Integration) - EHR connectivity is table stakes for SNF procurement; Tesla API maturity is an unresolved load-bearing unknown from prior modules

**JTBD Analysis**

| Persona | Primary JTBD | Emotional/Social JTBD | Current Workaround | Switching Trigger |
|---|---|---|---|---|
| Regional VP Ops, Multi-Site AL | When I face chronic CNA vacancies across sites, I want a reliable non-clinical task layer, so I can hold occupancy and avoid regulatory citations | Eliminate anxiety of being the operator cited for understaffing; be seen as operationally innovative, not care-cutting | Agency staff at 1.5-2x cost; cross-training; deferring non-urgent resident tasks | Published ROI from a peer facility; no liability incidents in first pilot cohort |
| CFO, SNF/Health System | When I review a $100K+ capex request for unproven hardware, I want verified labor-offset data, so I can justify the spend without absorbing all downside risk personally | Fear of approving a failed experiment that surfaces in the next board audit; wants to be seen as disciplined capital allocator, not naive early adopter | Status quo staffing plus incremental scheduling software (ShiftKey, CareRev) to reduce agency dependency | Insurer or CMS reimbursement pathway confirmed; outcomes data from a respected health system peer |
| Director of Nursing | When I am short-staffed on nights, I want reliable monitoring and alert coverage, so I can focus certified staff on clinical tasks and avoid adverse events | Fear of a fall or adverse event on her watch; wants to be known as a safety-first DON who uses every available resource | Reduced rounding frequency; redistributing CNA tasks to nurses; bed sensors and call buttons only | Successful 30-day pilot with no incidents; staff report reduced workload stress, not replacement anxiety |
| Resident Family, Premium AL | When I entrust my parent to a facility, I want assurance of continuous monitoring between staff visits, so I can feel confident they are safe when I cannot be present | Guilt about absence; wants to be seen as an attentive family member who chose the best care available | Frequent personal visits; daily check-in calls; personal monitoring devices (Apple Watch, fall sensor) | Robot framed as safety companion, not caregiver substitute; direct communication from the DON about scope and limitations |
| Integration Engineer, EHR Stack | When I connect a new clinical device to our EHR, I want a documented HL7/FHIR API with clear data governance, so I can integrate without creating a compliance gap or manual workaround | Fear of HIPAA liability traced back to her integration decision; wants to be the engineer who kept the stack clean, not the one who let in an unvetted vendor | Manual data entry bridging robot event logs into EHR; shadow IT workarounds; integration deferred pending vendor certification | SOC 2 Type II certification; FHIR-compliant API documentation; named implementation partner with Epic or PointClickCare experience |

**Agentic/Integration Note**

SNF and health system procurement is conditioned on connectivity to Epic or PointClickCare. Without a certified API, Optimus event data (falls, medication confirmations, rounding logs) cannot enter the clinical record, creating both a HIPAA compliance exposure and a care workflow break that nursing staff will not tolerate. Without programmatic access, facilities treat Optimus as an isolated device rather than an integrated care system, limiting adoption to informal monitoring use cases and excluding it from the billable care documentation workflows where the reimbursement case must ultimately be built.

**Critical Assessment**

The JTBD analysis surfaces a structural tension that runs through the entire initiative: the natural value proposition (labor displacement at scale) is precisely what the two highest-trust personas (Director of Nursing and Resident Family) will resist most, and both will accept Optimus only if narrowly framed as a safety supplement. A monitoring-and-alert product scoped to avoid resistance, however, competes poorly with $200/month SaaS alternatives (CarePredict, SafelyYou) at $30K+ hardware cost, and the CFO will not approve without outcomes data that does not yet exist. Most critically, the primary job this market wants done is not operational task coverage: it is trusted, consistent, human-quality presence for vulnerable people. Optimus is designed around a manufacturing efficiency frame (task throughput, labor substitution) that maps to a secondary job (operational continuity during shift gaps), not the primary job that commands premium willingness-to-pay from families and clinical credibility from nursing staff. The initiative is solving a real problem, but it risks building an expensive answer to the second-most-important question while the most important one, genuine human presence and relational care continuity, remains unaddressed by any technology on this horizon.

**Sources**

Jobs To Be Done framework: [Know Your Customers' Jobs to Be Done](https://hbr.org/2016/09/know-your-customers-jobs-to-be-done) - Christensen et al., HBR 2016; primary framework for functional, emotional, and social job dimensions

Competitive context (monitoring SaaS): [CarePredict](https://carepredict.com), [SafelyYou](https://safelyyou.com) - referenced as lower-cost alternatives for monitoring use cases

EHR integration context: [PointClickCare](https://pointclickcare.com), [Epic](https://www.epic.com) - referenced for SNF/health system integration requirements

Assumption testing: [Hidden Revenue Leaks: Test Your Assumptions](https://www.linkedin.com/pulse/hidden-revenue-leaks-test-your-assumptions-sean-o-neill/) - O'Neill; applied to the say/do gap between stated family preferences and revealed willingness to pay for robot care
**Selected Personas for JTBD Deep Dive**

Five personas selected from the ICP module using B2B rules (minimum 2 Buying Office, minimum 2 User), prioritized by budget influence and pain intensity:

1. VP Operations, Assisted Living Chain (Buying Office) - Controls the capital budget, owns the coalition-building mandate, and faces the most acute labor cost pressure in the TAM.
2. Director of Nursing / Clinical Lead (User) - Holds effective veto over any device near residents; the single highest-consequence gatekeeper in any purchase decision.
3. VA Assistive Technology Program Manager (Buying Office) - Represents the most accessible institutional procurement channel and the most realistic beachhead per the Market Sizing module.
4. Home Care Agency Director (User) - Distinct distribution channel where labor arbitrage math is most immediate; surfaces dispersed deployment constraints not visible in the institutional segment.
5. Robotics Integration Engineer (Technical User) - Surfaces the API and EHR integration requirements that determine whether Optimus can function inside existing care workflows; blocks or enables any commercial rollout beyond a single design-partner site.

**JTBD Analysis**

| Persona | Primary JTBD ("When I... I want to... so I can...") | Emotional/Social JTBD | Current Workaround | Switching Trigger |
|---|---|---|---|---|
| VP Operations, Assisted Living Chain | When CNA vacancy rates exceed 20%, I want a scalable labor alternative that holds staffing ratios, so I can control per-bed labor cost without losing occupancy. | Fears a regulatory fine or accreditation loss from chronic understaffing; wants to be seen by the board as operationally innovative, not reactive to a labor crisis. | Agency staffing (travel CNAs at 1.5-2x base cost), mandatory overtime, and facility-level hiring bonuses. | A peer operator publicly reports measurable staffing cost reduction from a 90-day pilot; or a state mandate fine exceeds robot deployment cost. |
| Director of Nursing / Clinical Lead | When a CMS survey approaches and adverse events are rising, I want proven fall-reduction technology, so I can protect our safety record and avoid deficiency citations. | Fears being held responsible for a resident injury from an unproven device; wants to be perceived as a patient safety champion who held the line on clinical standards. | Staff doubling on high-risk residents, paper-based fall risk protocols, and additional supervision shifts. | Peer-reviewed safety data from a real care setting (not a controlled lab) plus FDA clearance removing personal liability exposure. |
| VA Assistive Technology Program Manager | When rural veteran aide coverage fails, I want a VA-cleared assistive device on a compliant contract vehicle, so I can demonstrate program reach expansion to oversight stakeholders. | Fears congressional scrutiny if a veteran is harmed by an uncertified device; wants recognition as a careful steward of federal funds who expanded access responsibly. | Telehealth monitoring programs and in-home aides contracted through the VA Community Care Network. | FedRAMP-equivalent safety certification plus a VA contract vehicle (GSA schedule or IDIQ) enabling procurement without new legislative authority. |
| Home Care Agency Director | When a rural shift goes uncovered with no backup aide available, I want a device covering basic ADL support, so I can fulfill care plans without client attrition. | Fears losing a long-term client after a missed shift; wants to be seen as an innovative, reliable agency in a market with almost no visible differentiation. | Shift consolidation, client waitlists, and gig-aide contractors with inconsistent training and no continuity. | A per-visit or lease pricing model eliminating upfront capital risk; one visible successful deployment in their geographic market. |
| Robotics Integration Engineer | When operations requests a new hardware platform deployment, I want documented APIs mapping to EHR schemas, so I can build the safety monitoring pipelines regulators require before approving deployment. | Fears deploying a black-box system that fails mid-shift with no remote diagnostic path; wants to be known as the engineer who built a resilient, well-documented integration. | Manual data bridges between monitoring equipment and EHR; ad-hoc alert scripts layered onto existing platforms. | Published REST API documentation, a sandbox environment, and a named EHR integration partner validating the data model before deployment begins. |

**Agentic/Integration Note**

The Robotics Integration Engineer cannot begin deployment until Optimus exposes documented APIs for robot state, event logging, and resident interaction records that map to established EHR schemas (HL7 FHIR or proprietary PointClickCare and MatrixCare formats). Without this infrastructure, every facility deployment requires a custom bespoke integration - a cost and timeline multiplier that effectively blocks any commercial rollout beyond a single design-partner site. Tesla should treat the care platform API layer as a product release gate with named EHR integration partners, not a post-launch add-on.

**Critical Assessment**

The JTBD analysis exposes a fundamental positioning mismatch: the initiative's core value hypothesis centers on labor substitution (reducing CNA dependency and controlling per-bed cost), but the two gatekeepers with the highest influence and effective veto power - the Director of Nursing and the SNF Administrator - are not primarily motivated by labor cost. Their primary job is resident safety and regulatory compliance, and Optimus delivers nothing on either dimension today. Every switching trigger in this table requires either peer-reviewed clinical safety evidence or formal regulatory clearance before the relevant buyer will accept liability exposure - which means Tesla is attempting to sell into a safety-first procurement culture with a cost-first value proposition, a classic mismatch that stalls pilots before they start. The one credible exception is the VA Assistive Technology Program Manager, where mission alignment, established procurement channels, and a defined contract pathway create a lower-risk beachhead - but even that persona requires formal safety certification and a compliant contract vehicle as non-negotiable preconditions. The implication for investors is direct: the capital required to cross the clinical validation and regulatory clearance gap is not in the current Optimus product roadmap, and no buyer in this table will move without it.

**Sources**

JTBD Framework:
- [Know Your Customers' Jobs To Be Done](https://hbr.org/2016/09/know-your-customers-jobs-to-be-done) - Clayton Christensen's foundational JTBD framework applied to persona analysis

Prior Module Outputs Informing Persona Selection:
- ICP module: persona definitions, influence ratings, fit scores, and budget holder analysis
- Initial Framing module: regulatory gap analysis and FDA clearance status
- Market Sizing module: VA procurement channel accessibility assessment

Regulatory and Procurement Context:
- [CMS Staffing Mandate Rule (2024)](https://www.cms.gov/newsroom/fact-sheets/cms-issues-final-rule-minimum-staffing-standards-long-term-care-facilities) - switching trigger evidence for VP Operations persona
- [VA Prosthetics and Sensory Aids Service](https://www.prosthetics.va.gov) - VA contract vehicle and procurement compliance requirements informing VA AT Program Manager switching trigger
- [HL7 FHIR Standard](https://hl7.org/fhir/) - EHR interoperability schema referenced in Robotics Integration Engineer row
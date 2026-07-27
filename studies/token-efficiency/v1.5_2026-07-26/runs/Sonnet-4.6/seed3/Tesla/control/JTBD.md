**Selected Personas**

| # | Persona | Category | Selection Rationale |
|---|---------|----------|---------------------|
| 1 | Assisted Living Operator COO | Buying Office | Beachhead buyer; highest Optimus fit score (4/5); acute vacancy urgency closest to near-term pilot budget |
| 2 | SNF Administrator/CEO | Buying Office | Controls largest care labor spend; faces hardest regulatory pressure (CMS 3.48 hrs/resident/day mandate) |
| 3 | Director of Nursing/Clinical Lead | User | Clinical gatekeeper whose veto overrides any operator-level greenlight regardless of commercial enthusiasm |
| 4 | Healthcare IT/Integration Engineer | User | EHR integration is a hard deployment dependency; unresolved, it blocks scale even after clinical approval |
| 5 | Home Care Agency Operations Director | Any | Only segment with no institutional alternative for thin-supply geographies; tests unstructured environment feasibility |

**JTBD Analysis Table**

Acronyms used below: ADL = activities of daily living; CNA = certified nursing assistant; FHIR = HL7 Fast Healthcare Interoperability Resources standard; RaaS = Robot-as-a-Service; AMDA = Society for Post-Acute and Long-Term Care Medicine; AAPACN = American Association of Post-Acute Care Nursing.

| Persona | Primary JTBD ("When I... I want to... so I can...") | Emotional/Social JTBD | Current Workaround | Switching Trigger |
|---------|------------------------------------------------------|----------------------|-------------------|-------------------|
| Assisted Living Operator COO | When I face aide vacancy rates above 15%, I want a deployable labor substitute that passes state licensing review, so I can stabilize cost per resident without degrading care ratings | Anxiety over facility reputation decay; wants to be seen as an innovative operator attracting private-pay residents | Overtime for existing CNAs; agency staffing at 1.5-2x cost; accept lower occupancy | Third-party pilot data showing fall-rate neutrality; liability coverage confirmed by insurer; RaaS price below agency staffing breakeven |
| SNF Administrator/CEO | When CMS auditors review staffing logs, I want documented coverage at 3.48 hrs/resident/day, so I can avoid civil monetary penalties and license revocation | Fear of enforcement action and board-level reputational damage; wants to be seen as a compliance-first operator by residents' families | Mandatory overtime; temporary staffing agencies; geographic recruiting campaigns | CMS formally recognizing robot-assisted hours in staffing calculations; peer-reviewed clinical safety evidence from a non-Tesla source |
| Director of Nursing/Clinical Lead | When a new care technology is proposed for my unit, I want proof it will not increase fall risk or dignity violations, so I can endorse it without personal liability exposure | Deep anxiety about resident harm; professional identity depends on being seen as a safety champion, not an efficiency instrument | Manual observation rounds; wearable sensor alerts (CarePredict); caregiver cameras; no autonomous alternatives currently in use | Peer-reviewed safety data from an accredited institution; endorsement by AMDA or AAPACN; zero adverse events across a 12-month supervised pilot |
| Healthcare IT/Integration Engineer | When a device generates care event data, I want a FHIR-compliant API writing to PointClickCare or Epic automatically, so I can satisfy CMS audit trail requirements without custom middleware | Anxiety about undocumented compliance gaps; wants to be seen as an architect who did not introduce a regulatory liability | Manual data exports; spreadsheet bridges between systems; nurse-entered documentation | Published Optimus SDK with FHIR-compliant endpoints and a reference integration for at least one major EHR vendor |
| Home Care Agency Operations Director | When I cannot staff a rural or underserved geography, I want a lightly supervised robot completing ADL tasks, so I can serve clients without proportional headcount growth | Anxiety about abandoning clients in thin-supply areas; wants to be seen as solving access, not cutting corners | Longer aide travel routes; reduced visit frequency; training family members as informal caregivers | Demonstrated task reliability in an unstructured home environment; confirmed in-home insurance coverage; unit cost below current travel plus labor cost |

**Agentic/Integration Note**

The Healthcare IT/Integration Engineer persona exposes a hard product gap: no confirmed Optimus developer SDK or FHIR-compliant telemetry API exists as of mid-2026. Without programmatic access to robot care event logs, the audit trail use case most readily justifiable to CFOs cannot be delivered. If Tesla cannot publish an EHR integration pathway before pilots scale, IT engineers will become deployment blockers rather than enablers, adding months to facility-level procurement timelines even after clinical and operational approval is secured.

**Critical Assessment**

The five JTBD expose a structural mismatch between what Optimus can plausibly deliver in 12-24 months and what institutional buyers will actually pay for. The Assisted Living COO and SNF Administrator are not primarily hiring a labor substitute; they are buying compliance coverage, liability containment, and regulatory defensibility. Optimus cannot perform this primary job until CMS formally recognizes robot-assisted hours in staffing calculations, a policy change with no confirmed pathway or timeline as of mid-2026. The Director of Nursing's JTBD creates an equally structural catch-22: clinical volume is required to generate the safety data that clinical deployment requires to begin. The Healthcare IT/Integration Engineer confirms a second hard gap: no SDK means the highest-ROI use case (automated care documentation) is currently undeliverable. The only persona whose primary JTBD Optimus could plausibly begin addressing now is the Home Care Agency Operations Director in supervised pilot settings, but this segment carries the smallest deal sizes, the most fragmented buyer base, and physically the hardest deployment environment. The initiative is pursuing a secondary job (labor augmentation) while the four primary jobs buyers will pay to have done (compliance certification, clinical validation, liability management, EHR integration) remain structurally unmet. This is the central investment risk: technically impressive hardware may be commercially irrelevant to the jobs that move budget.

**Sources**

Jobs To Be Done framework:
- [Know Your Customers' Jobs to Be Done](https://hbr.org/2016/09/know-your-customers-jobs-to-be-done) - Clayton Christensen, HBR 2016; JTBD structure and format

Regulatory and clinical context (carried forward from prior modules):
- [CMS Minimum Staffing Standards Final Rule (2024)](https://www.cms.gov/newsroom/fact-sheets/cms-issues-final-rule-minimum-staffing-standards-long-term-care-facilities) - SNF staffing calculation trigger for SNF Administrator JTBD
- [CarePredict](https://carepredict.com) - current workaround reference for Director of Nursing persona

Clinical and professional bodies:
- [AMDA - Society for Post-Acute and Long-Term Care Medicine](https://paltc.org) - clinical endorsement pathway reference
- [AAPACN - American Association of Post-Acute Care Nursing](https://www.aapacn.org) - nursing professional body endorsement reference

Integration standards:
- [HL7 FHIR R4 Standard](https://hl7.org/fhir/) - EHR integration API standard referenced in Healthcare IT JTBD
- [PointClickCare](https://pointclickcare.com) - long-term care EHR platform referenced as integration target
- [Epic Systems](https://www.epic.com) - acute care EHR platform referenced as integration target
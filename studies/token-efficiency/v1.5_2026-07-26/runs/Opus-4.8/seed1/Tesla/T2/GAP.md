**Gap Executive Summary.** The press release describes a fleet of supervised humanoids reliably offloading fetching, mobility prompts, and continuous monitoring inside operator facilities, integrated into nurse-call and EHR via a certified care-task API, with an auditable zero-harm record. Current Optimus is a pre-production R&D platform: walking and basic manipulation demos (several teleoperated, e.g. the 2024 Cybercab event), reported hand/actuator yield problems, no autonomous operation in unstructured spaces, no care product, no safety certification, no care-channel, and no shipping unit at the est $20–40K target. The gap is very large and is dominated not by hardware feasibility but by autonomous reliability, safety certification, and an entirely unbuilt go-to-market. The critical path runs through supervised low-acuity autonomy plus a verified safety record, because every revenue claim depends on it.

**Minimum Sellable Product (MSP).** The minimum a progressive senior-living operator would actually pay for: a small supervised fleet (5–20 units) performing two or three narrowly-scoped, non-clinical tasks (fetching/carrying light items, mobility/medication reminders, and passive continuous monitoring with fall-alert routing) inside a single structured facility, under staff supervision, with a human teleoperator allowed as a fallback. It must integrate fall/status alerts into the existing nurse-call system and produce a daily report of labor-hours offloaded and incident count. Priced as a managed service (RaaS) per unit-month against specific agency hours offloaded, not as a $20–40K device sale. In: supervised autonomy with teleop fallback, monitoring + alerting, nurse-call integration, incident logging. Out: home/consumer deployment, any lifting/transfer/medication administration, full EHR write-back, unsupervised operation, household sales.

**Effort and Risk for Critical Gaps.**

**Autonomous low-acuity task reliability in facilities (XL).** Risk: tasks remain teleop-dependent, gutting unit economics and labor ROI. If unclosed: a teleop-assisted v1 can still launch credibly as a managed service, but margin and scale story weaken materially.

**Verified safety record / certification (L, and slow regardless of effort).** Risk: a single publicized incident is existential; certification timelines are outside Tesla's control. If unclosed: no v1. This is non-negotiable; without supervised pilot safety data, no CNO signs.

**Care-task API + nurse-call/EHR integration (M).** Risk: closed-appliance perception blocks IT/procurement at fleet scale. If unclosed: a v1 with one-way fall alerts into nurse-call is sufficient for early pilots; full EHR write-back can wait.

**Care-channel sales motion + RaaS pricing/legal opinion (M).** Risk: Tesla has no eldercare GTM and no FDA-threshold legal clarity. If unclosed: cannot price or sell; a written non-device legal opinion is a v1 prerequisite.

**Unit cost at est $20–40K (L).** Risk: BOM and hand-actuator yields overshoot. If unclosed: RaaS pricing absorbs higher cost short-term, so this does not block a pilot v1, only mass scale.

**What Can We Cut from v1? What's Non-Negotiable?**

**Non-Negotiable for v1:** supervised operation with reliable execution of two or three low-acuity tasks (teleop fallback acceptable); zero-harm safety performance with audit logging; one-way integration into nurse-call/fall-alert; a legal opinion that the task set is below medical-device classification; behavioral KPI capture (hours offloaded, incident rate). Without these, no operator pays.

**Cut from v1:** all home/household/consumer deployment; any high-acuity or clinical task (lifting, transfers, medication administration); full bidirectional EHR integration; an open developer API platform; the est $20–40K consumer price point; companionship features.

**Gray zone (flag for discussion):** degree of permitted teleoperation (improves reliability but erodes the autonomy/cost narrative investors are underwriting); whether to launch US-first or Japan-first given divergent acceptance and reimbursement; and whether to lead as a Tesla-branded fleet or via a RaaS intermediary that could later commoditize the hardware.

**Gap Analysis Table.**

| Press Release Claim | Current Reality | Gap Severity | Action |
|---|---|---|---|
| Reliable autonomous fetching/monitoring in facilities | R&D demos, some teleoperated; no unstructured autonomy | Critical | Build |
| Auditable zero-harm safety record + certification | None; no clearance, no pilot incident data | Critical | Build/Partner |
| Certified care-task API into nurse-call/EHR | No care API or connectors exist | Major | Build |
| Care-channel sales + operator pilots live | No eldercare GTM or pilots | Major | Build/Partner |
| Unit at est $20–40K | Pre-production; reported actuator/hand yield issues | Major | Build |

**Internal FAQ (IDEO Desirability / Feasibility / Viability).** Desirability: operator pain (20%+ vacancy) is real and behavioral, but pilot-to-paid conversion is unproven; do low-acuity tasks offload a full enough labor increment to matter? Feasibility: supervised facility autonomy is plausible within the horizon; unsupervised home autonomy is not, which is why the MSP is facility-only with teleop fallback. Viability: only credible as RaaS priced against agency hours, gated on multi-site pilot ROI; treat as a staged option, not a committed build.

Sources:
- IDEO Desirability/Feasibility/Viability: https://designthinking.ideo.com - structuring the internal FAQ.
- Amazon Working Backwards: https://www.aboutamazon.com/news/workplace/working-backwards - press-release-to-reality gap method.
- [Tesla Optimus](https://www.tesla.com/we-robot) - current program status and demonstrated capability claims (marketing source; treat optimistically biased).
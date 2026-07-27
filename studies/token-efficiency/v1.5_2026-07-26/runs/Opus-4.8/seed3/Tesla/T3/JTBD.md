**Selected Personas (top 5 for JTBD deep dive)**

Treating this as B2B2C/Physical-Operational (per the reclassification in prior modules), the selection balances the largest budget pools (payer, COO) with the gatekeepers who can veto (Director of Nursing), the emotional consumer buyer (adult child), and the integration layer.

1. **Facility COO / VP Operations** - largest near-term transactable budget; owns the labor-substitution ROI case.
2. **Payer / LTC insurer or govt officer** - deepest budget pool; controls reimbursement that unlocks every downstream segment.
3. **Adult-child caregiver / household buyer** - the emotional core buyer for the private-home thesis; funds the purchase.
4. **Director of Nursing / care-staff operator** - the veto-holder; adoption fails without operator buy-in regardless of COO intent.
5. **Facilities/IT integration engineer** - agentic/integration persona; gates fleet-scale deployment into nurse-call, EHR, and sensor stacks.

**JTBD Analysis Table**

| Persona | Primary JTBD | Emotional/Social JTBD | Current Workaround | Switching Trigger |
|---|---|---|---|---|
| Facility COO | When agency-staffing costs spike and night shifts go unfilled, I want a predictable-cost labor substitute, so I can hit staffing ratios without blowing capex. | Anxiety: being the operator caught understaffed in an incident. Wants to be seen as the innovator who solved the labor crisis, not the guinea pig. | Agency temps, overtime, sign-on bonuses, sensor/fall-detection tech, importing care labor. | Audited per-shift cost below agency labor PLUS a safety certification that transfers liability risk. |
| Payer / LTC insurer | When the demographic cost curve becomes unsustainable, I want reimbursable aids that cut per-capita care cost, so I can contain population spend. | Anxiety: funding an unproven device that harms a senior and triggers scandal. Wants to be seen as fiscally prudent and evidence-led. | Funding human home-care hours, family-caregiver stipends, lower-cost monitoring tech. | A reimbursement code backed by clinical trial evidence of reduced hospitalizations or care hours. |
| Adult-child caregiver | When my distant parent is at fall risk after a hospital discharge, I want reliable supervision and help, so I can keep them independent without quitting my life. | Anxiety: guilt of "warehousing" a parent. Wants to be seen (by siblings, self) as the devoted child who did right, not the one who outsourced care to a machine. | Hiring private aides, family rota, ElliQ/Alexa, cameras, moving parent in or to a facility. | A trusted brand demonstrating a parent is genuinely safer, at a price below ongoing aide cost (est $20–30/hr). |
| Director of Nursing | When a new aid enters my care plan, I want it to reduce risk and workflow disruption, so I can protect residents and my license. | Anxiety: liability if the robot errs on my watch. Wants to be seen as protecting staff jobs and resident dignity, not replacing human touch. | Trained human staff, established protocols, union-negotiated ratios. | Peer-facility evidence of zero safety incidents plus proof it augments (not replaces) staff. |
| IT integration engineer | When deploying a fleet across sites, I want open APIs into nurse-call, EHR, and scheduling, so I can orchestrate units without bespoke glue code. | Anxiety: owning a closed black box no one can debug. Wants to be seen as the architect who avoided vendor lock-in. | Manual config, point integrations, vendor professional services, avoiding closed platforms. | A documented, stable API and fleet-telemetry layer; absent today, deployment stalls at pilot. |

**Agentic/Integration Note:** At fleet scale the binding requirement is a documented API surface (nurse-call events, EHR care-plan read/write, scheduling, telemetry, OTA fleet management). If Optimus ships as a closed appliance with no programmatic access, each multi-site rollout becomes a custom integration project, capping deployment at single-site pilots and ceding the orchestration layer to a third party. This is not the near-term gating persona, but it determines whether the model scales past trials.

**B2C Research Rigor**

**SAY/DO gap:** The adult-child JTBD is the most attitudinally-validated and least behaviorally-proven. Surveys consistently show families say they want a parent to "age in place" and would pay for safety, but revealed behavior shows price elasticity collapses intent: actual adoption of even cheap companion tech (ElliQ, cameras) is modest, and a est $20–30k humanoid has no behavioral precedent. Flag this JTBD as unvalidated. The COO and payer JTBDs rest on harder behavioral evidence (agency-cost line items, reimbursement spend), making them safer to underwrite.

**Price elasticity:** Every workaround here is cheaper or already-funded. Families default to free family labor; facilities have amortized human staffing; payers fund existing hours. The robot must beat not a premium alternative but an entrenched, partially-free one. Demand that looks strong in interviews will not survive the price tag absent reimbursement.

**Critical Assessment**

The personas' most intense, best-funded job is labor-cost substitution under a transferable-liability and certified-safety umbrella (COO and payer) - and that is precisely the job Optimus cannot yet do, because no safety certification, clinical evidence, or autonomous (non-teleoperated) capability exists. The initiative as framed (companionship, reminders, household tasks for affluent homes) chases the adult-child persona, whose job is real but emotionally driven, attitudinally-validated, and price-elastic, while the primary institutional job stays unmet. That is a genuine mismatch: we are building toward the secondary, sentiment-led buyer because they are easier to imagine, not the primary, budget-rich buyer who actually moves the market. The honest read for an investor: the right problem is "certified, liability-bounded labor substitution at audited cost below human care," and progress on safety certification and autonomy - not hardware demos or home-comfort features - is the only milestone that de-risks this thesis.

Sources
- [Jobs To Be Done / Christensen](https://hbr.org/2016/09/know-your-customers-jobs-to-be-done) - JTBD framing and Milkshake "job" logic
- [OECD Long-Term Care](https://www.oecd.org/health/long-term-care.htm) - caregiver shortage, payer cost-curve context
- [1X Technologies NEO](https://www.1x.tech) - consumer-home pricing and buyer anchor
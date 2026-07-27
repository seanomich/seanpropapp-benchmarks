**Top 5 Personas Selected for JTBD Deep Dive**

The prior modules override the provided B2B/Digital tag toward B2B2C/Physical-Operational. I retain the B2B selection rule (the budget sits with the operator) but apply consumer-research rigor to the household persona.

- **VP Operations / COO (Buying Office):** Holds the labor-cost line item that funds the pilot; closest to the largest near-term budget pool.
- **Chief Clinical / Nursing Officer (Buying Office):** The likeliest deal-killer; her safety job-to-be-done gates every dollar of revenue.
- **Facility Caregiver / Aide (User):** The daily operator whose adoption or resistance determines whether the unit delivers any ROI.
- **Integration / Care-platform Engineer (Agentic User):** Owns the EHR/nurse-call workflow fit; without him the robot is an island.
- **Affluent Private-Pay Household / Adult Child (Consumer):** Largest long-term pool; included to stress-test whether the institutional wedge ever reaches the home thesis.

**JTBD Analysis Table**

| Persona | Primary JTBD | Emotional/Social JTBD | Current Workaround | Switching Trigger |
|---|---|---|---|---|
| VP Operations / COO | When I cannot fill shifts despite wage hikes, I want to cover non-clinical tasks without headcount, so I can hit staffing ratios and protect margin. | Eliminate anxiety of a regulator or family lawsuit over an unstaffed floor; be seen as the operator who modernized care, not who gambled on robots. | Agency/temp labor at premium rates; overtime; raising private-pay fees; accepting vacancy. | A peer chain publicizes a working pilot (FOMO) plus a credible ROI case showing payback under agency-labor cost. |
| Chief Clinical Officer | When a new device enters my facility, I want documented proof it cannot harm a frail resident, so I can defend care quality clinically and legally. | Remove fear of being the name on an incident report; be respected as the guardian of resident safety, never the one who let in unproven tech. | Strict vendor vetting; refusing or quarantining unproven autonomy; insisting on human supervision. | Safety certification plus liability underwriting that transfers risk off her signature; supervised, bounded tasks only. |
| Facility Caregiver / Aide | When I am exhausted from fetching, lifting, and night checks, I want a tool to absorb the physical strain, so I can focus on human care and finish my shift intact. | Relief from burnout and injury anxiety; fear of being replaced; wants to be seen as caregiver, not machine-minder. | Manual labor; teaming up for transfers; skipping non-urgent checks; quitting (high turnover). | A unit that visibly reduces her physical load without threatening her job, introduced with union buy-in. |
| Integration Engineer (Agentic) | When I onboard new care-tech, I want open APIs into EHR, nurse-call, and scheduling, so I can fit it into existing workflows without rip-and-replace. | Avoid the dread of owning a closed black box; be seen as the architect who keeps the stack interoperable. | Custom middleware; manual data re-entry; rejecting closed systems outright. | A published, stable care-data and fleet-orchestration API with reference integrations. |
| Affluent Household / Adult Child | When I worry my parent will fall alone at home, I want trustworthy supervision, so I can keep them aging in place and protect my peace of mind. | Relieve guilt and dread of a 3am call; be seen as the devoted child who did everything, not who outsourced care to a machine. | Human aides ($25–35/hr); medical-alert pendants; family rotation; eventual facility placement. | A proven safety record from facility deployments plus a price below sustained human-aide cost. |

**Agentic/Integration Note:** The Integration Engineer's job is decisive but unserved: no published Optimus care API exists. Required surface is read/write access to EHR, nurse-call, fall-detection, and scheduling, plus a fleet-orchestration layer to task multiple units. If the product cannot be reached programmatically, it cannot enter the operator's clinical workflow and becomes a stranded demo; whoever ships that API first captures the care-data lock-in described in the ICP module.

**SAY/DO Gap:** The household persona's JTBD is almost entirely attitudinal. Surveys consistently show strong stated demand for aging-in-place tech, yet revealed behavior (low sustained uptake of companion robots like ElliQ outside subsidized programs, and continued reliance on human aides) tells a different story. Treat the household switching trigger as unvalidated. The operator personas are sturdier because their JTBD is backed by behavioral evidence: they already buy fall sensors, EHR, and agency labor at scale.

**Price Elasticity:** Every workaround here is cheaper or already sunk. The household's human-aide alternative, though expensive hourly, requires no $20–30K capital outlay and carries no residual-value risk; demand collapses fast if the robot is priced as a substitute rather than a clear net saving. Operator willingness-to-pay holds only where the unit beats agency-labor cost on a documented payback.

**Critical Assessment**

The personas' most intense, behaviorally-evidenced job is labor substitution under a staffing crisis, and Optimus does map to that line item, so the initiative is aimed at a real problem. But the binding constraint is not desirability; it is the Chief Clinical Officer's safety-defensibility job and the underwriter's risk job, neither of which a humanoid can satisfy today. The initiative therefore risks solving the operator's CFO problem (cost) while leaving the clinical gatekeeper's problem (proven, certified, liability-transferred safety) unmet, and that second job is the one that actually unlocks the budget. The household thesis rests on stated rather than revealed demand and should be treated as a future option, not a near-term market. Honest read: the right problem is identified, but the initiative as framed under-invests in the certification, supervised-autonomy, and liability infrastructure that the true economic gatekeepers require to say yes.

Sources:
- [Jobs To Be Done](https://hbr.org/2016/09/know-your-customers-jobs-to-be-done) - persona JTBD structure (Christensen framework)
- [Intuition Robotics ElliQ](https://elliq.com) - revealed-behavior precedent for household care-tech adoption
- [OECD Health Statistics](https://www.oecd.org/health/health-data.htm) - care-labor cost baseline informing operator willingness-to-pay
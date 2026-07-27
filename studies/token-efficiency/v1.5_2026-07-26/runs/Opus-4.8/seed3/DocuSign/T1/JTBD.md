**Selected Personas for JTBD Deep Dive**

1. **VP Sales / Revenue Operations** (Buying Office) — Beachhead budget holder; owns deal-desk velocity and feels contract delay as lost revenue most acutely.
2. **General Counsel / Legal Ops Director** (Buying Office) — Highest-ACV expansion budget; controls AI-risk sign-off, the central go-live gate.
3. **Contract Manager / Paralegal** (User) — Daily redliner; adoption driver whose behavior determines whether the workspace is used or abandoned.
4. **IT / Integration Engineer** (User) — Controls data access, IAM, and security gates; enabler whose API and compliance requirements shape feasibility.
5. **AI / Agentic Tool Builder** (Agentic) — Emerging 12-month persona; either a disintermediation threat or, via a negotiation API, a distribution channel.

**JTBD Analysis Table**

| Persona | Primary JTBD ("When I... I want to... so I can...") | Emotional/Social JTBD | Current Workaround | Switching Trigger |
|---------|------------------------------------------------------|----------------------|-------------------|-------------------|
| VP Sales / RevOps | When a deal stalls in legal review, I want to compress redline turnaround to hours, so I can hit quarter-end and protect forecast | Eliminate anxiety of slipped deals; be seen as the leader who unblocks revenue, not a bottleneck | Slack-chasing legal; manual deal-desk queues; pre-approved fallback clause libraries in spreadsheets | A lost or delayed deal traced to contract latency; CRO mandate on cycle-time |
| GC / Legal Ops Director | When my team is buried in contract volume, I want AI to surface risky terms and standardize positions, so I can scale review without headcount | Avoid the career-ending bad clause; be perceived as a strategic enabler, not "Dr. No" | Ironclad/Icertis CLM; clause playbooks; outside counsel for overflow; manual triage | Proven AI accuracy on their paper; defensible audit trail; renewal of existing CLM |
| Contract Manager / Paralegal | When I redline the tenth NDA today, I want suggested edits grounded in our prior agreements, so I can finish faster with fewer errors | Stop feeling like a copy-paste machine; be trusted as accurate, not error-prone | Word track-changes; copy-pasting from old contracts; personal clause snippets | Tool genuinely saves keystrokes inside their existing Word flow; manager mandate |
| IT / Integration Engineer | When a new tool requests our agreement data, I want clean APIs and SSO/security controls, so I can deploy without opening a breach surface | Avoid being blamed for a data leak; be seen as enabling, not blocking, the business | Custom middleware; restricting access; manual data exports; security-review backlog | SOC 2 / data-residency proof; native IAM integration; security team approval |
| AI / Agentic Tool Builder | When I build an agent that negotiates terms, I want programmatic access to contract logic and clause data, so I can automate the workflow end-to-end | Build something defensible before incumbents close the gap; be seen as ahead of the curve | Scraping Word docs; LLM-on-PDF pipelines; Copilot/Harvey APIs; ungrounded generation | An exposed, well-documented negotiation API with grounded agreement data |

**Agentic / Integration Note**

The AI/Agentic Tool Builder makes API surface a strategic, not technical, question. If DocuSign exposes a grounded negotiation API (clause retrieval, position recommendation, redline generation against the IAM repository), agent-builders become a distribution channel that drives consumption revenue. If the workspace is UI-only and not programmatically accessible, agents route around it: they scrape Word documents, call Copilot or Harvey, and DocuSign loses the negotiation layer to whoever owns the API. The defensible asset is the proprietary agreement data, not the redlining interface, so the API is the moat, not a feature.

**Critical Assessment**

The JTBD reveal a real but uncomfortable mismatch. The two budget holders (VP RevOps and GC) are buying speed and risk-reduction, yet the most intense, validated pain (cycle-time latency) is felt by RevOps while the deepest budget and stickiness sit with Legal, whose dominant job is to avoid the career-ending bad clause; that job is satisfied by trust and auditability, not by a faster redlining UI, and AI accuracy on a customer's own paper is still unproven. The Contract Manager's job, "save me keystrokes inside Word," is the adoption linchpin, and it is precisely the job Microsoft Copilot is best positioned to satisfy for free inside the tool people already use, which means the standalone "negotiation workspace" risks solving a secondary convenience problem while the primary jobs (trusted risk judgment for Legal, guaranteed deal velocity for Sales) remain only partially addressed. The initiative is solving the right problem only if it wins on grounded accuracy from proprietary agreement data and an agent-accessible API; if it ships as another redline UI, it addresses a job the incumbent workflow (Word + Copilot) already covers, and the budget-holder pain stays unmet. This is the single most important thing to validate before funding.

Sources
- Jobs To Be Done (Christensen): https://hbr.org/2016/09/know-your-customers-jobs-to-be-done - JTBD framing and "When I... I want to... so I can..." structure.
- When Code Gets Cheap, What Comes After SaaS? (Sean O'Neill): https://www.linkedin.com/pulse/when-code-gets-cheap-what-comes-after-saas-sean-o-neill-kfsve/ - API-as-moat and UI commoditization applied to the agentic note and critical assessment.
- Prior modules (ICP, Market Sizing, Initial Framing) - persona fit scores, budget pools, Copilot threat, IAM data-asset thesis.
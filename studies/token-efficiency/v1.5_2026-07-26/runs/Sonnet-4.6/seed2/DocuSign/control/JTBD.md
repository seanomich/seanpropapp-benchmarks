**Persona Selection**

1. General Counsel / CLO (Buying Office) - Budget approver for all legal tech; controls risk posture and sets the acceptance threshold for AI in contract workflows.
2. VP Legal Operations (Key User) - Highest fit score in ICP (5/5); daily pain maps directly to AI redlining, playbook enforcement, and cycle time reduction.
3. Commercial Counsel / Senior Associate (Key User) - Executes every redline; adoption velocity lives or dies on whether this persona finds the workspace faster than their current Word-and-email routine.
4. VP Procurement / CPO (Buying Office) - Second independent budget pool for supplier contract volume; cross-sell expansion beyond legal ops requires winning this persona.
5. Integration Engineer / AI Tool Builder (Agentic/Integration User) - Gating factor for enterprise scalability; agentic contract pipelines run through this persona's API access, and DocuSign's weakness here is an active competitive risk.

**JTBD Analysis**

| Persona | Primary JTBD ("When I... I want to... so I can...") | Emotional/Social JTBD | Current Workaround | Switching Trigger |
|---|---|---|---|---|
| General Counsel / CLO | When I am accountable for contract risk, I want AI suggestions that stay within approved playbooks, so I can reduce outside counsel spend and demonstrate compliance to the board. | Eliminate anxiety that AI hallucinations create unenforceable terms. Wants to be seen as a modernizer who did not trade speed for risk. | Periodic outside counsel audits; inconsistent Word-based checklists across teams. | A high-profile missed obligation traced to playbook non-enforcement; peer GC case study showing measurable risk reduction. |
| VP Legal Operations | When I manage redlining workflows, I want clause libraries enforced automatically, so I can cut cycle time and eliminate manual escalation bottlenecks. | Anxious about being blamed for slow deal cycles. Wants to be seen as the operator who made legal a business accelerator, not a bottleneck. | Manual Word redlines, email chains, Slack escalations for non-standard terms. | Peer legal ops benchmark showing 30%+ reduction in negotiation rounds from AI-assisted redlining. |
| Commercial Counsel / Senior Associate | When I am negotiating a commercial agreement, I want real-time fallback guidance, so I can close deals faster without escalating every non-standard clause to senior counsel. | Anxious about missing a liability exposure. Wants to be seen as autonomous and commercially capable, not a bottleneck. | Printed playbook PDFs, Slack consultations with senior counsel, context-switching across Word and internal wikis. | A workspace that surfaces clause guidance in context, eliminating the context switch to a separate reference tool. |
| VP Procurement / CPO | When I manage high-volume supplier contracts, I want non-standard payment and liability terms flagged automatically, so I can reduce off-contract spend and missed renewal dates. | Anxious about auto-renewals and unfavorable terms slipping through under volume pressure. Wants to be seen as commercially disciplined. | Spreadsheet tracking of key dates; partial ERP integration; manual analyst review. | ERP integration (SAP, Coupa) that surfaces contract risk flags inside existing procurement dashboards rather than a separate UI. |
| Integration Engineer / AI Tool Builder | When I build contract automation pipelines, I want a stable API exposing negotiation status, clause flags, and approval triggers, so I can connect the workspace to CRM and CLM systems without manual handoffs. | Anxious about building on an immature API that changes without warning. Wants to be seen as the engineer who eliminated the last manual handoff in the contract workflow. | Custom webhook integrations to DocuSign eSign, manual data exports to Salesforce or Workday, brittle middleware scripts. | A published, versioned negotiation API with a documented event schema and a public changelog commitment. |

**Agentic / Integration Note**

The Integration Engineer persona determines whether AI Contract Negotiation Workspace becomes infrastructure or a point tool. Without a documented, stable API surface for negotiation events (clause flag raised, fallback accepted, escalation triggered), legal teams cannot wire the workspace into broader RevOps, CLM, or CRM automation. If DocuSign cannot be accessed programmatically, agentic contract pipelines will route through Harvey, Ironclad, or Microsoft Copilot - all of which are investing ahead of DocuSign in API-first extensibility.

**Critical Assessment**

The JTBD analysis surfaces a dangerous sequence dependency: the General Counsel approves budget only after the risk governance concern is satisfied, which means the product must credibly demonstrate playbook fidelity before a single enterprise deal closes - yet the feature most likely to drive daily adoption, real-time fallback guidance for Commercial Counsel, creates exactly the AI hallucination exposure that will make GCs hesitate. DocuSign is building into a trust gap, not past it. The Procurement persona represents a genuine second budget entry point, but its switching trigger (ERP integration) is a capability DocuSign has not credibly delivered, and the ICP analysis rated Icertis and SAP Ariba as stronger fits for that workflow. The most structurally important gap is the Integration Engineer: if DocuSign does not publish a versioned negotiation API within 12 months, competitors will own the agentic layer and the workspace becomes a UI-only tool in an increasingly API-first enterprise stack. The initiative is solving the right functional problem but has not yet confronted the trust, integration, and API-readiness prerequisites that must be met before that functional solution can be sold.

**Sources**

JTBD Framework:
- [Jobs To Be Done - Clayton Christensen, HBR](https://hbr.org/2016/09/know-your-customers-jobs-to-be-done) - JTBD analytical structure applied throughout

Prior Module Context:
- ICP and Persona module (prior output) - persona definitions, fit scores, and pain point framing used to select and structure JTBD rows
- Initial Framing module (prior output) - competitive context (Harvey, Ironclad, Microsoft Copilot) referenced in Agentic Note and Critical Assessment

Methodology:
- [Build vs Buy](https://www.linkedin.com/pulse/build-vs-buy-make-beer-taste-better-sean-o-neill/) - switching trigger dynamics and DIY threat framing
- [Hidden Revenue Leaks](https://www.linkedin.com/pulse/hidden-revenue-leaks-test-your-assumptions-sean-o-neill/) - assumption testing applied in Critical Assessment
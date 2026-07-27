**Selected Personas**

B2B selection rules applied: 2 Buying Office (General Counsel, VP Procurement), 2 Key User (Legal Operations Manager, Sales Ops / RevOps Lead), 1 Agentic/Integration (Legal Technology Architect). Ranked by budget proximity and pain intensity.

1. General Counsel - Controls the legal budget and personally owns contract liability; highest willingness to pay once trust and data security thresholds are met
2. VP Procurement - Tests whether the workspace can expand beyond legal into a procurement budget already defended by Icertis and SAP Ariba
3. Legal Operations Manager - Highest-leverage internal champion; daily adoption rate determines whether expansion ARR materializes or stalls
4. Sales Ops / RevOps Lead - Fastest ROI cycle, most urgent pain, and strongest existing DocuSign relationship; most likely first buyer and reference account
5. Legal Technology Architect - Controls enterprise integration approval; determines whether the workspace embeds in the tech stack or gets blocked at InfoSec review

**JTBD Analysis**

| Persona | Primary JTBD ("When I... I want to... so I can...") | Emotional/Social JTBD | Current Workaround | Switching Trigger |
|---|---|---|---|---|
| General Counsel | When I face contract backlogs, I want AI playbook enforcement, so I can redirect attorney hours to material risk and prove ROI to the CFO | Anxiety: a missed clause creates liability I personally own. Wants to be seen as a strategic risk partner, not a bottleneck | Outside counsel review, manual redline tracking via email threads, standalone CLM with limited AI | Measurable outside counsel spend reduction within 90 days; auditable data residency controls that survive InfoSec review |
| VP Procurement | When managing 200+ active vendor renewals, I want standardized clause enforcement, so I can reduce cycle time and eliminate maverick spend | Anxiety: a contract signed outside approved terms triggers an audit finding. Wants to be perceived as operationally rigorous | SAP Ariba or Icertis for major spend categories; email and spreadsheets for tail vendor agreements | Native ERP integration and proven CLM displacement without full re-implementation cost |
| Legal Operations Manager | When enforcing the negotiation playbook at scale, I want auto-redlining and deviation routing, so I can reduce review cycles from days to hours | Anxiety: attorneys bypassing the system and negotiating via email, creating version control chaos. Wants to be recognized as the architect of legal efficiency | Manual playbook PDFs, attorney judgment calls, Confluence or Notion clause libraries | Playbook compliance reporting and time-to-signature dashboards; clean integration with matter management systems |
| Sales Ops / RevOps Lead | When a deal is stuck in legal review, I want real-time contract status and pre-approved fallback terms, so I can unblock revenue without GC escalation | Anxiety: a delayed contract pushes a deal past quarter-end. Wants to be the person who removes friction from revenue, not the one who creates it | Salesforce tasks and Slack pings to the legal team; manual contract status spreadsheets | CRM-embedded status notifications; self-service access to an approved fallback clause library without legal sign-off per use |
| Legal Technology Architect | When evaluating a legal workflow tool, I want robust API access, SSO, and data residency controls, so I can integrate it without creating a compliance gap | Anxiety: a tool rejected by InfoSec wastes months of evaluation time. Wants to be seen as the gatekeeper who protected the firm from a bad deployment | RFP-driven vendor evaluation with security questionnaires; proof-of-concept integrations in sandbox environments | Full API documentation, ISO 27001 certification, and a reference customer in the same regulated industry |

**Agentic/Integration Note**

Legal Technology Architects are increasingly being asked to support internal AI agents that query contract repositories, flag clause deviations, and auto-route agreements without human intervention in the workflow. If DocuSign's API surface cannot support programmatic read/write access to contract objects, clause libraries, and negotiation state, enterprise legal ops teams will route agentic workflows through Harvey AI or Ironclad's API layer instead. API displacement is a silent risk: it does not appear in seat counts or renewal signals until the integration layer is already lost.

**Critical Assessment**

The JTBD analysis surfaces a structural tension in the initiative's premise. The most urgent, budget-linked jobs across all five personas converge on three outcomes: reducing legal bottleneck in revenue cycles (Sales Ops), enforcing playbook compliance without attorney intervention (Legal Ops), and proving legal team ROI through measurable cost reduction (GC). The AI Contract Negotiation Workspace is plausibly the right solution for all three - but only if it delivers measurable outcomes within 60-90 days of deployment, before budget owners reallocate attention. The deeper risk is the VP Procurement persona: their most important job is clause enforcement inside an ERP ecosystem where SAP Ariba and Icertis already hold deep integrations, and switching cost is high enough to stall the sale entirely regardless of AI quality. The investor question - whether DocuSign can move beyond signature into contract decision-making - is a credible thesis for the legal ops and RevOps segments, where current workarounds are genuinely painful and DocuSign's trust equity provides a real entry point. It is a weak thesis in enterprise procurement, where the job is already served by entrenched incumbents. The initiative should anchor its early beachhead in legal ops and RevOps, where the switching trigger is clear and the path to a referenceable case is shortest, and treat procurement expansion as a phase two motion rather than a co-equal entry point.

**Sources**

- [Jobs To Be Done - Harvard Business Review](https://hbr.org/2016/09/know-your-customers-jobs-to-be-done) - Christensen JTBD framework applied to persona analysis
- [DocuSign IAM Platform](https://www.docusign.com/products/intelligent-agreement-management) - product scope informing JTBD alignment
- [Ironclad Customer Stories](https://ironcladapp.com/customers/) - legal ops and GC buying pattern evidence for workarounds and switching triggers
- [Sean O'Neill - Hidden Cost of Unusable B2B Software](https://www.linkedin.com/pulse/hidden-cost-unusable-b2b-software-sean-o-neill-mpiue/) - internal champion dynamics and adoption risk framing
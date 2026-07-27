**Selected Personas**

Five personas are drawn from the prior ICP output. B2B rules require at least 2 Buying Office, at least 2 Key User, and 1 from any category. Priority is given to personas closest to the largest budget pools and most acute pain.

1. **General Counsel / CLO** (Buying Office) - Highest budget authority; owns the legal risk mandate and controls the make-or-buy decision for CLM investment.
2. **VP Legal Operations** (Buying Office) - Highest ICP fit score (5/5); the primary operational buyer and most natural upsell from DocuSign's existing workflow position.
3. **Commercial Counsel / Contract Manager** (Key User) - Highest daily-use intensity; the most direct beneficiary of AI-assisted redlining and clause intelligence.
4. **Sales Operations / RevOps Lead** (Key User) - Controls contract-to-close velocity and bridges legal and commercial budget holders at the deal level.
5. **Integration Engineer / Developer** (Agentic/Integration User) - Determines whether IAM becomes a developer platform or remains signing infrastructure; the agentic disruption linchpin.

**JTBD Analysis**

| Persona | Primary JTBD ("When I... I want to... so I can...") | Emotional/Social JTBD | Current Workaround | Switching Trigger |
|---|---|---|---|---|
| General Counsel / CLO | When I approve high-volume contracts, I want AI to flag non-standard risk terms automatically, so I can reduce outside counsel spend without sacrificing risk standards. | Anxiety: a buried clause creates unreported liability. Social: be seen by the board as a proactive risk manager, not a legal cost center. | Sampling review by senior associates; outside counsel escalation for high-value deals; institutional memory substitutes for systematic clause tracking. | A contract incident (regulatory fine, revenue leak, missed auto-renewal) that exposes the gap between what was signed and what was reviewed. |
| VP Legal Operations | When I manage contract volume under a headcount freeze, I want to enforce redline playbooks automatically, so I can cut turnaround time without adding staff. | Anxiety: unable to justify team size when throughput stalls. Social: be seen as operationally excellent, not a headcount-heavy process layer. | Excel trackers, manual playbook PDFs, Slack-based redline coordination; version control via email chains. | A headcount freeze combined with deal volume growth that makes the manual workload visibly unsustainable to senior leadership. |
| Commercial Counsel / Contract Manager | When I receive counterparty paper, I want to identify non-standard clauses instantly and access pre-approved alternatives, so I can close redlines in days, not weeks. | Anxiety: missing a problematic clause that later becomes a dispute. Social: be seen as fast and commercially savvy, not the deal team's bottleneck. | Word side-by-side comparison, personal clause libraries in OneNote or shared drives, informal guidance from senior colleagues. | A counterparty draft so complex that manual review exceeds two days, or a manager who tracks turnaround time and flags delays. |
| Sales Operations / RevOps Lead | When a deal is stalled in legal review, I want real-time contract status and escalation paths, so I can protect forecast accuracy and quarterly revenue targets. | Anxiety: losing forecast visibility when legal is a black box. Social: be seen as the person who unblocks revenue obstacles, not someone who adds to them. | Salesforce deal stage updates relayed via Slack from legal; ad hoc escalations to General Counsel when deals stall at quarter-end. | A missed quarter where legal delay is the documented root cause, or a CRO who mandates contract-to-close SLAs tied to team compensation. |
| Integration Engineer / Developer | When embedding contract intelligence into CRM workflows, I want a stable clause-level API, so I can automate playbook triggers without building fragile custom middleware. | Anxiety: building on an immature API that breaks or lacks data granularity. Social: be seen as delivering integration value, not creating technical debt for the business. | Custom connectors on the eSign API, workaround middleware layers, limited contract metadata pushed to downstream systems manually. | A stable, documented IAM API with sandbox access and clause-level schema that cuts integration time from weeks to days. |

**Agentic/Integration Note**

The Integration Engineer persona represents the platform-or-pipe decision for IAM. Without a stable, clause-level API with robust schema documentation, developers building legal workflow automation will integrate Harvey or Spellbook directly into CRM and procurement systems, routing around DocuSign entirely. Programmatic access is the difference between IAM becoming an intelligent platform and DocuSign reverting to signing infrastructure while AI-native tools capture the decision layer above it.

**Critical Assessment**

The JTBD analysis confirms genuine, acute operational pain for Commercial Counsel and VP Legal Operations, where AI-assisted negotiation directly addresses daily workload and represents a clear improvement over today's workarounds. However, the highest-budget persona (the General Counsel) is buying risk visibility and outside counsel cost control at a portfolio level, not faster redlines: the primary job is risk management, not cycle time. The initiative as currently framed primarily solves the speed and process layer, which maps to mid-market deal sizes and VP Legal Ops budgets, not GC-level CLM investment decisions. To command enterprise deal sizes and break into GC budget, DocuSign must credibly position IAM as a portfolio-level risk intelligence tool, not a workflow efficiency tool; without that reframe, the AI Contract Negotiation Workspace competes on price against Juro and Spellbook rather than on risk mandate against Ironclad and Icertis.

**Sources**

- [Clayton Christensen's Jobs To Be Done](https://hbr.org/2016/09/know-your-customers-jobs-to-be-done) - JTBD framework and persona job analysis methodology
- [DocuSign IAM Platform](https://www.docusign.com/products/intelligent-agreement-management) - product scope used to assess workaround and switching trigger realism
- [Ironclad](https://ironcladapp.com) - legal ops persona workflow reference and competitive framing
- [Harvey AI](https://harvey.ai) - agentic integration threat context for Integration Engineer persona
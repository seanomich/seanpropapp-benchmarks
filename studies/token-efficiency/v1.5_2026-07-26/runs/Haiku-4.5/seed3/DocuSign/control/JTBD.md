**Top 5 Personas for JTBD Deep Dive**

**General Counsel / Chief Legal Officer** - Buying office, highest budget authority ($200–350K deals), controls legal tech spend, represents largest long-term revenue pool. Strategic motivation to reduce contract risk and compliance exposure.

**VP Procurement / Head of Sourcing** - Buying office, significant budget authority ($50–75K), highest-volume target segment (4K–6K organizations), clear ROI on cost reduction and deal acceleration.

**Contract Manager / Counsel** - User persona, day-to-day negotiation execution, primary adoption driver, most intense pain point (manual redline tracking across dozens of contracts).

**Buyer / Procurement Specialist** - User persona, high-volume negotiation workload, direct control over deal economics and timeline, strongest operational motivation for faster closure.

**Procurement Systems / Integration Engineer** - Technical stakeholder, gates enterprise adoption in procurement automation environments (Ariba, Coupa, Jaggr), determines whether platform becomes core infrastructure or peripheral tool.

---

**JTBD Analysis Table**

| Persona | Primary JTBD | Emotional/Social JTBD | Current Workaround | Switching Trigger |
|---------|------|------|------|------|
| **General Counsel / CLO** | When I review supplier or customer contract terms, I want to understand negotiation risk and alignment with legal precedent, so I can approve terms confidently while flagging unacceptable deviations before deal closure. | Anxiety about missed legal risk and compliance violations; need to be perceived as business enabler (accelerator) rather than deal bottleneck; concern about AI explainability in legal recommendations. | Manual clause-by-clause review, external counsel engagement for large deals, precedent lookups across fragmented email and document archives. | Demonstrable risk reduction (quantified compliance gaps caught, visual comparison to historical precedent), faster GC review cycles (<48 hours), transparent reasoning for all recommendations. |
| **VP Procurement / Head of Sourcing** | When I negotiate supplier contracts under cost reduction targets, I want to benchmark current terms against historical supplier and market data, so I can identify cost-saving opportunities and negotiate confidently with hard numbers. | Pressure to hit procurement savings targets and be seen as strategic to CFO; frustration from repetitive negotiation of identical clauses with different vendors. | Email redlines, spreadsheet tracking, reliance on buyer intuition and past experience, occasional external benchmarking consultant requests. | Visible cost savings (est 5–10% term improvement), faster deal closure (40%+ negotiation cycle reduction), accessible benchmark data citeable in supplier conversations. |
| **Contract Manager / Counsel** | When I receive a redline from supplier or internal stakeholder, I want to quickly identify which terms deviate from company standard and route to appropriate approver, so I can focus on exceptions and complex language rather than routine verification. | Fatigue from repetitive clause review and manual email tracking; desire for autonomy to flag issues independently; frustration with scattered approval workflows. | Manual clause-by-clause comparison against internal templates, email-based redline chains with spotty audit trails, ad hoc escalation to lawyers based on intuition. | 50%+ reduction in routine review time, automated escalation routing that cuts back-and-forth cycles, visible improvement in approval SLA compliance. |
| **Buyer / Procurement Specialist** | When I negotiate terms with a new vendor, I want access to historical terms and guidance on acceptable ranges for key clauses, so I can negotiate confidently and close faster without escalating every issue to legal. | Stress from negotiation pressure and fear of unfavorable concessions; need to be perceived as effective negotiator who closes deals, not someone who creates delays. | Limited historical contract access (locked in legal's system), repetitive re-negotiation of same payment terms and delivery SLAs, frequent escalation to legal for approval. | Fast precedent access, AI-recommended acceptable term ranges, reduced legal approval cycles, faster deal closure without sacrificing terms. |
| **Procurement Systems / Integration Engineer** | When integrating negotiation output into procurement systems, I want to access negotiation results and approved terms programmatically and route them directly to approval workflows, so I can eliminate manual data entry and keep procurement records synchronized. | Frustration with point solutions that don't integrate cleanly, pressure to reduce manual handoffs and support requests, need to be seen as procurement automation enabler. | Manual export of negotiation results into Excel, API-to-EDI translation, custom Python scripts for data mapping, custom vendor integrations. | Purpose-built negotiation APIs with documented Ariba/Coupa/Jaggr data mappings, webhook-based approval routing, published batch import formats for procurement systems. |

---

**Agentic / Integration Note**

The Procurement Systems / Integration Engineer persona reveals a critical vulnerability: if DocuSign Negotiation Workspace cannot be accessed programmatically, large enterprises will either build costly custom integrations (IT burden, stickiness risk) or choose competitors with native procurement system integration (Salesforce, SAP, Oracle). For enterprise adoption in procurement-heavy verticals, purpose-built APIs are table stakes, not a roadmap item. Absence of API capability significantly reduces platform durability as buyers mature procurement automation.

---

**Critical Assessment**

These five JTBDs cluster around three distinct value propositions: risk and compliance (GC), cost optimization and speed (VP Procurement), and operational efficiency (Contract Manager, Buyer, Engineer). The initiative addresses all three, but success hinges on resolving an implicit tension: General Counsel prioritizes risk verification and audit trails; VP Procurement prioritizes deal velocity. An AI that recommends expedited approval will be rejected by legal; an AI that slows for compliance verification will fail to compress procurement timelines. The strongest switching triggers are quantified, time-based outcomes (cycle time reduction, cost savings, approval SLA compliance) measurable within 90 days. Without early operational proof, adoption stalls at pilot stage. The initiative also assumes sufficient training data (historical contracts plus negotiation outcomes) to generate reliable, defensible recommendations; sparse or unstructured internal data will undermine model quality and adoption. Finally, success with GC and Procurement personas does not guarantee buy-in from the Procurement Systems Engineer; if DocuSign ships negotiation as a standalone UI rather than a platform capability with clean APIs, it becomes peripheral infrastructure, not core to enterprise procurement automation.

---

**Sources**

- Clayton Christensen, "Know Your Customers' Jobs To Be Done" (HBR, September 2016) - https://hbr.org/2016/09/know-your-customers-jobs-to-be-done
- ICP Definition and Personas Table (prior module output)
- DocuSign FY2024 10-K filing
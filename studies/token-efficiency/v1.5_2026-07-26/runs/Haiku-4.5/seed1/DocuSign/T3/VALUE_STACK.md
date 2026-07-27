The Value Stack represents the layered architecture of how value is created and captured across the technology ecosystem serving DocuSign's financial services and legal ICP, from infrastructure through end customer.

**Current Value Chain Before AI Contract Negotiation Workspace**

| Layer | Player | Annual Value Captured | Role |
|-------|--------|----------------------|------|
| End Customer (Enterprise Legal/Procurement) | Financial Services CLOs, CPOs | $0 captured; value received: risk management + cycle time savings | Buyer; absorbs cost and risk of negotiation bottleneck |
| eSignature + CLM Platform | DocuSign | $300–500M (est.) from enterprise/mid-market | Transaction infrastructure; basic governance; emerging Analyzer |
| Focused AI Analysis (Post-Execution) | Evisort, LawGeex | $15–100M (est. combined) | Risk flagging post-signature; no workflow integration; pure-play vulnerability |
| Enterprise Systems | Salesforce, SAP, NetSuite | $4–6B (est. global enterprise portfolio; contracts component <5%) | ERP integration; procurement workflow; no contract domain depth |
| Legal Research & Compliance | LexisNexis, Westlaw, Bloomberg | $2–3B (est.) | Reference; playbook sourcing; knowledge base (not negotiation guidance) |
| Cloud Infrastructure | AWS, Azure | $50–100M (est. from DocuSign/Evisort/LawGeex) | Compute; storage; embeddings infrastructure |
| Foundation Models | OpenAI, Anthropic | $50–200M (est. from DocuSign licensing) | Inference; reasoning; grounding |
| DIY Builds (In-House Engineering) | 15–20% of Fortune 500 enterprises | $100–200M (est. equivalent spend if outsourced) | Custom playbook engines; term extraction; risk rule engines |
| Systems Integrators | Deloitte, Accenture, EY | $200–400M (est.) | Implementation; change management; playbook design |

**DocuSign's Current and Projected Position**

DocuSign today owns the transaction layer (eSignature) and is expanding into governance (Analyzer). The AI Contract Negotiation Workspace repositions DocuSign from post-signature analysis (Analyzer's domain) into pre-execution decision guidance, directly competing with Evisort/LawGeex but with workflow integration as differentiator. If successful, DocuSign captures $150–300K annual contract value from enterprise financial services by embedding negotiation governance into the signature workflow. This displaces pure-play analysis tools and reduces DIY rationale by 40–60% (one integrated workflow vs. multiple point-solution integrations).

---

**Part B: Code Cost Curve Impact**

The Code Cost Curve is the observed trend that the cost to produce equivalent code output halves approximately every 12 months, driven by generative AI coding tools and improving model inference efficiency. See [When Code Gets Cheap: What Comes After SaaS?](https://www.linkedin.com/pulse/when-code-gets-cheap-what-comes-after-saas-sean-o-neill-kfsve/)

**What Gets Cheaper for Competitors and Prospects**

As code costs fall, three capabilities become commoditized within 12–18 months: (1) **Basic term extraction** (identifying and classifying clauses; currently performed by Evisort/LawGeex, increasingly replicable by enterprises with LLM APIs); (2) **Commodity risk flagging** (matching terms against simple rule sets and industry checklists; requires no proprietary data); (3) **Boilerplate redline suggestions** (standard language templates for common clause types; knowledge exists in public legal databases). The DIY threat is real: one engineer, 3–6 months, $100K infrastructure can replicate 70% of basic analysis capability. This compresses pricing 30–50% for analysis-only competitors (Evisort, LawGeex) within 12–18 months.

**What Gets MORE Valuable**

Five elements become more valuable, not less, as code costs fall:

1. **Proprietary deal outcome data** - which specific term changes actually reduced disputes or saved money for *your* company across 500+ deals
2. **Institutionalized playbooks** - encoded policy thresholds (e.g., "never accept >2% gross-up clauses in supply contracts") specific to an industry or company's risk appetite
3. **Governance and audit trails** - defensible, auditable reasoning for decisions (critical for financial services compliance; horizontal platforms cannot provide this at enterprise scale)
4. **Cross-functional alignment infrastructure** - CLO/CPO/CFO co-ownership workflow; hard to replicate without domain context
5. **Legal domain expertise** - specific knowledge of financial services, M&A, supply chain risk that Evisort and LawGeex hold via domain hires; hard to compress into prompts

DocuSign's advantage is #3 and #4 (built-in governance + workflow integration). Its deficit is #1, #2, and #5 (no 5-year deal history, no playbook library, no financial services legal expertise hired to date).

**Timeline Pressure**

By 18 months (late 2027): horizontal platforms (Salesforce, Microsoft) have embedded basic negotiation AI at <$50K attach, insufficient to displace DocuSign but eroding willingness-to-pay. By 24 months (mid-2028): DIY builds achieve 70%+ feature parity; DocuSign pricing pressure becomes acute unless domain depth is demonstrable. **Critical threshold: DocuSign must establish >60% suggestion acceptance and >10-day cycle time reduction in financial services pilots by Q4 2026, or category narrative collapses and pricing compresses to $80–120K ACV (vs. $150–300K target).**

---

**Part C: Winners and Losers (1-3 Year Horizon)**

**Winners**: Governance and compliance layer owners (DocuSign, if it emphasizes audit defensibility over speed); legal domain specialists (law firms offering playbook consulting, regulatory expertise); proprietary data owners (companies with 5+ years of deal outcome instrumentation). Suppliers of institutional memory infrastructure capture surplus as enterprises realize contract outcomes are a financial performance lever.

**Losers**: Pure-play post-execution analysis tools (Evisort, LawGeex) without workflow integration; undifferentiated CLM vendors lacking domain depth (Apptio, legacy Icertis); documentation-centric tools. Commodity analysis collapses to <$30K ACV. **Legal labor faces near-term displacement risk**: junior attorneys and paralegals whose primary function is boilerplate review and basic flagging see 30–50% demand reduction in 24 months without scope expansion to higher-value negotiations. This is a real workforce disruption, even if Jevons Paradox eventually expands total contract volume.

DocuSign's position depends on execution: **winning** if it can own governance + domain depth + cycle-time reduction; **losing** if it's perceived as "Analyzer with a UI improvement" or "faster eSignature experience."

---

**Part D: Jevons Paradox Assessment**

The Jevons Paradox states that as technological progress increases the efficiency of resource use, total consumption of that resource tends to increase rather than decrease (see [Jevons Paradox](https://en.wikipedia.org/wiki/Jevons_paradox)). As contract negotiation becomes faster and cheaper, financial services organizations should increase deal volume and complexity—more M&A, more supply chain restructuring, more financing. But surplus capture is not guaranteed. DocuSign is on the **surplus-capture spectrum** if: (1) CFOs perceive contract negotiation as a financial lever worth investing in (uncertain); (2) centralized governance creates switching costs (integration, playbooks, role-based access); (3) proprietary data (outcome instrumentation) compounds over time. DocuSign is on the **commodity-pressure spectrum** if it's perceived as simply faster redlines without institutional memory or cross-functional coordination.

**To shift from commodity pressure toward surplus capture:** DocuSign must make contract outcomes a financial reporting line item. The repositioning is not "negotiate faster"; it is "make contract decisions financial performance levers." This requires CFO co-ownership, not just legal control. Absent this reframe, demand will increase but DocuSign's pricing does not—a classic Jevons scenario where the end-customer captures the surplus, not the technology supplier.

---

**Sources**

- O'Neill, S., "When Code Gets Cheap, What Comes After SaaS?": https://www.linkedin.com/pulse/when-code-gets-cheap-what-comes-after-saas-sean-o-neill-kfsve/ (Code Cost Curve, Value Stack, surplus capture vs. commodity pressure)
- Jevons Paradox: https://en.wikipedia.org/wiki/Jevons_paradox (economic efficiency and resource consumption)
- Prior modules: Competitive Landscape, Market Sizing, ICP, JTBD, Positioning Statement
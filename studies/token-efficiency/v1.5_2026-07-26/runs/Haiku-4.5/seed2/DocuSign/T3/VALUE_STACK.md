The Value Stack represents the layered architecture of value creation and capture across the ecosystem serving enterprise contract negotiation, from foundational infrastructure through end-customer outcomes.

**Current Value Chain (Pre-AI Negotiation Workspace)**

| Player | Value Captured | Annual Revenue/Spend | Role |
|---|---|---|---|
| End Customer (Enterprise) | Faster deal closure, risk mitigation, advisory cost control | $500K–$2M external counsel + $100–200K software | Acquires and uses contract tools; negotiates with external firms and counterparties |
| External Counsel Firms | Legal review, risk flagging, negotiation support | $500K–$2M per enterprise CPO; $200–500K per GC | Escalation layer for non-standard contracts; currently irreplaceable for novel terms |
| CLM Software (DocuSign, Coupa, SAP Ariba) | System of record; contract repository; basic workflow | $40–200K per enterprise | Post-negotiation execution and storage; visibility into portfolio but no upstream influence |
| Specialized AI Legal Tools (Ironclad, LawGeex) | Narrow risk flagging and review automation | $30–150K ACV; est $200–400M TAM (immature market) | Point solution; legal-only; lacks workflow integration and procurement context |
| Consultants / Systems Integrators | Process redesign, implementation, training | 10–15% of software deal value | One-time implementation margin; limited recurring value |
| Foundation Models (OpenAI, Anthropic, etc.) | Base LLM capability | $0–20 per 1M tokens | Commodified; anyone can access; no defensible value capture |
| Cloud Infrastructure | Hosting, compute, compliance | Embedded in software pricing | Tablestakes; no defensible advantage |

**DocuSign with AI Contract Negotiation Workspace**

DocuSign shifts from "System of Record" (post-negotiation repository) to "System of Context" (negotiation-time guidance). Position in stack:

- **Moves upstream:** Captures $30–80K additional module by embedding real-time AI into procurement and legal workflows (Salesforce, Coupa, Ariba)
- **Displaces:** Partial external counsel work (routine redlines, term matching); generic DIY ChatGPT experiments
- **Protects:** CLM stickiness by making DocuSign the nexus of contract decision-making, not just execution
- **Does NOT displace:** External counsel for truly novel or highly risky contracts (still requires human judgment)

Winner in this ecosystem: DocuSign if it can lock workflow integration moat and proprietary customer data advantage. Loser: external counsel for routine matters (pricing pressure); specialized point solutions (Ironclad, LawGeex) if DocuSign integrates deeper than they do.

---

**The Code Cost Curve and Value Reshuffling**

[When Code Gets Cheap: What Comes After SaaS?](https://www.linkedin.com/pulse/when-code-gets-cheap-what-comes-after-saas-sean-o-neill-kfsve/) documents that the cost to produce equivalent code output halves approximately every 12 months. Over the next 1–3 years, this compression reshuffles value across the contract negotiation stack.

**What Gets Cheaper for Competitors and DocuSign's Prospects**

- Basic redline generation and term comparison (LLM + vector search)
- Historical contract retrieval and pattern matching
- Generic risk flagging (missing insurance, indemnity, payment terms)
- Procurement cost-optimization ("standard terms in your industry")
- DIY implementation for competitors (cheaper LLM APIs + open-source integrations)

By 12 months, any startup or internal team can deploy a ChatGPT-wrapped redline tool that handles 60–70% of routine contracts. By 18–24 months, autonomous agents (Devin, OpenAI Operator, or computer-use models) will handle 70%+ of standardized contracts without human review. This is not speculation; agents are already capable of this in controlled settings.

**What Gets MORE Valuable as Code Costs Collapse**

- Proprietary customer deal history (25K enterprises, millions of contracts = defensible training data; competitors cannot replicate without customer consent)
- Workflow embedding depth (native Salesforce/Coupa/Ariba connectors = switching cost >$100K + retraining + process redesign)
- Commercial judgment enforcement (company-specific margin thresholds, policy rules, escalation logic—not generic LLM output)
- Trust and compliance infrastructure (audit trails, SOC 2 II, legal-grade documentation; agents cannot provide this)
- Portfolio-level governance (enforcing term consistency across $100M+ spend; generic tools ignore company policy)

**Timeline Pressure: When Defensibility Becomes Critical**

- **12 months:** DIY and startup alternatives commoditize basic redlines and term matching. DocuSign's "real-time guidance" feature loses differentiation unless embedded deeply in workflows.
- **18–24 months:** Autonomous agents move upmarket and handle 60%+ of non-precedent contracts. Generic AI legal tools collapse to $10–20K. DocuSign's pricing power erodes unless proprietary data and workflow moat are visible in customer outcomes.
- **24–36 months:** Full commoditization of basic functions. Defensibility depends entirely on workflow switching cost + proprietary training data + enforcement of client-specific policies. If those moats don't exist, DocuSign competes on generic LLM quality and loses pricing power.

Critical decision: **Does DocuSign invest now in proprietary customer data infrastructure (training on 25K+ deal histories) and workflow embedding depth (Salesforce/Coupa APIs), or risk commoditization by 18–24 months?** This is not a phase 2 question; it determines whether the AI Negotiation Workspace becomes a defensible revenue stream or a feature that loses $30–50K ACV to DIY within 24 months.

---

**Winners and Losers (1–3 Year Horizon)**

**Winners**
- DocuSign, if it builds and maintains workflow switching costs + proprietary customer data moat
- Salesforce, Coupa, Ariba (enterprise platform incumbents embedding AI; become AI distribution layer)
- Audit and compliance layer (legal-grade documentation, trail infrastructure; agents need this)

**Losers**
- Ironclad, LawGeex, Contract.ai (point solutions; will be acquired or commoditized to $10–20K ACV within 18–24 mo)
- External counsel (pricing pressure; advisory fees for routine matters shift from $500K–$2M to $100–200K as in-house AI handles 70%+)
- Consultants and systems integrators (DIY deployment speeds up; one-time implementation margin compresses)

DocuSign's position is contested. It has the distribution advantage today, but only if it invests in defensible moats now. Competitors with better workflow integration (Salesforce native AI) or better proprietary data (competitor with larger customer base) could leapfrog.

---

**Jevons Paradox: Will DocuSign Capture the Surplus or Face Commodity Pressure?**

The Jevons Paradox states that as a resource becomes cheaper, total consumption increases, but not all producers capture the surplus. Contract negotiation efficiency will increase demand (more deals negotiated faster), but the question is: does DocuSign capture the upside as pricing power, or does pricing collapse while volume grows (commodity pressure)?

**Surplus Capture Path (High Switching Cost):** DocuSign owns the workflow (Salesforce connector = months to replicate), trains its models on customer data (competitors cannot access), enforces company-specific policies (generic agents cannot replicate). Customers perceive DocuSign as irreplaceable. Pricing holds at $40–80K even as code costs fall. Total contract volume rises; DocuSign captures revenue proportional to volume growth.

**Commodity Pressure Path (Generic LLM Quality Matters):** Competitors build similar integrations in 6–12 months. LLM quality becomes the differentiator, not switching cost. Pricing collapses to $10–20K as customers perceive DocuSign as "good enough but not essential." Total contract volume rises, but DocuSign's revenue per customer drops 50–75%.

**What It Would Take to Shift Toward Surplus Capture:**

1. Begin training proprietary models on customer data immediately (12–18 month lead time before competitive LLMs catch up)
2. Make switching cost irreversible by integrating approval workflows, policy enforcement, and audit trails so deeply that re-platforming requires cross-functional effort (6–9 month competitive moat)
3. Demonstrate measurable customer outcomes tied to proprietary data (margin improvement, cycle time, risk) that generic agents cannot replicate
4. Price on value (margin improvement in dollars) not on feature lists (faster than competitors)

Today, DocuSign has the ingredients for surplus capture (distribution, customer data, workflow position). But competitors will move fast. The window to lock defensibility is 12–18 months. Miss that window, and DocuSign becomes a commodity player competing on LLM quality, where OpenAI, Anthropic, and Mistral have the advantage.

---

**Sources**

- When Code Gets Cheap, What Comes After SaaS?: https://www.linkedin.com/pulse/when-code-gets-cheap-what-comes-after-saas-sean-o-neill-kfsve/ (Code Cost Curve, value stack analysis, moat disruption)
- Jevons Paradox: https://en.wikipedia.org/wiki/Jevons_paradox
**ICP Definition**

**Ideal target organization:** Mid-market to lower-enterprise companies (200–5,000 employees) in the existing DocuSign base across US/UK/ANZ/EMEA, with high contract volume but no dedicated CLM platform: SaaS, professional services, manufacturing, and high-velocity sales/procurement orgs. Maturity sweet spot is the company that has outgrown email-and-Word redlining but cannot justify an Icertis/SirionLabs deployment.

**Trigger events:** A spike in contract volume (funding round, M&A, new sales motion); a legal team capacity crisis (hiring freeze, GC asking to "do more with less"); a compliance or risk incident from a missed clause; or a DocuSign renewal/QBR where IAM cross-sell is pitched.

**Budget holder:** General Counsel or VP Legal for the legal-led motion; VP Sales Operations or CPO (procurement) for the commercial motion. The wallet sits in the legal/ops software line, frequently the same budget DocuSign e-signature already draws from, creating genuine buying-office adjacency rather than a new budget fight.

**Personas Table**

| Persona (Role, Buy Influence) | Key Jobs & Pain Points | DocuSign Fit (1-5) |
|---|---|---|
| General Counsel / VP Legal (H) | Reduce legal bottleneck, control risk, standardize clauses without growing headcount. Pain: legal seen as deal blocker; no visibility into negotiation status. | 4 - core value alignment, but DocuSign lacks upstream credibility vs Ironclad/Icertis |
| VP Sales Ops / Revenue Ops (H) | Accelerate deal cycle time, self-serve standard contracts, stop waiting on legal. Pain: stalled deals, manual redlining. | 5 - strongest fit; owns the signature relationship and feels the speed pain directly |
| Chief Procurement Officer (M) | Standardize vendor terms, flag risky clauses, enforce playbooks at scale. Pain: inconsistent third-paper terms. | 3 - real need but procurement CLM is contested, deep-integration territory |
| Contract Manager / Legal Ops (H daily use) | Daily drafting, redlining, version control, obligation tracking. Pain: clause hunting, manual comparison. | 5 - primary daily user; Lexion/Iris features map directly to this workflow |
| In-house Counsel / Paralegal (M, Key User) | Faster first-pass review, risk surfacing, fallback clause suggestions. Pain: repetitive low-value review. | 4 - strong utility, but competes with Spellbook/Copilot inside Word |
| Integration Engineer / RevOps Developer (M, Agentic) | Connect Workspace to CRM/CPQ/ERP, trigger negotiation flows via API, embed in deal desk. Pain: closed systems, brittle integrations. | 3 - DocuSign has APIs but agentic/CLM API maturity unproven |

**Agentic Tool Builder (12-month relevance):** Moderate and rising. Within 12 months the more pressing agentic actor is the buy-side AI agent doing first-pass redline on the counterparty's behalf, not an internal builder. DocuSign should expose negotiation APIs/MCP endpoints so deal-desk automation and third-party legal agents transact through the Workspace rather than around it. Today this persona is small but strategically load-bearing for defensibility.

**Who Are We Missing?**

The internal hypothesis over-indexes on Legal as buyer. Revenue Ops may be the faster, larger wallet because it already owns the DocuSign relationship and feels deal-velocity pain acutely. Overlooked: the counterparty (buy-side) whose AI agents will negotiate against the Workspace, and SMB self-serve users who may bypass sales entirely. Internal resistance risk: outside counsel and risk-averse GCs may block AI-suggested redlines on liability grounds, stalling adoption even where sales demand exists.

**Sources**
- [DocuSign IAM / Lexion](https://www.docusign.com/newsroom) - product capability mapping to personas
- Jobs To Be Done: https://hbr.org/2016/09/know-your-customers-jobs-to-be-done - persona jobs/pains framing
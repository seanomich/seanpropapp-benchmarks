The vision describes a full-feature decision support platform with 50+ playbooks, comprehensive ERP integration, and mature governance guardrails. Current DocuSign reality is a signature and contract lifecycle management platform with zero AI negotiation capabilities. Closing this gap requires building or acquiring five major components (AI negotiation engine, playbook library, ERP connectors, governance engine, UI/UX for redline collaboration) on an eight-month runway to MVP. The critical path is validating that the procurement-independence assumption holds in a real pilot (do GCs actually accept <20% override rates?) and resolving the build-versus-partner decision on the AI engine.

**Minimum Sellable Product (MSP)**

Customers will pay for a product that delivers procurement-driven negotiation with light legal oversight on standard-form contracts. The MSP must include: (1) AI-driven playbook execution for eight to ten vendor and procurement contract templates (not 50), with clear reasoning for each recommended term; (2) integration to SAP and Oracle, covering 60–70% of the enterprise target base; (3) redline tracking and market benchmarking for three to five key terms (payment, liability, termination, IP ownership, limitation of damages); (4) basic audit logging and escalation rules for contracts >$1M; (5) email and DocuSign integration, requiring no workflow overhaul. The MSP does NOT include agentic autonomous execution, advanced governance policy engines, or 50-playbook library breadth. Procurement operators and contract managers are primary users; GC participation is validation and override, not primary entry.

**Effort and Risk for Critical Gaps**

AI Negotiation Engine. Effort: **XL if building from scratch; M if partnering.** Risk: Build extends timeline 16–20 weeks and locks DocuSign into a custom LLM strategy. Partnership (with LawGeex, Levity, or equivalent) accelerates deployment but limits customization and playbook depth. Outcome if skipped: The entire MSP collapses; this is the core differentiator. **Decision: Partner or acquire lightweight AI reasoning layer; avoid building from zero.**

Playbook Library (eight to ten templates). Effort: **L (3–4 weeks).** Risk: Templates don't generalize; enterprise customers demand custom playbooks immediately, creating post-sales support burden. Can skip?: **No.** Customers need two to three working, battle-tested templates at launch to validate the model before committing to procurement adoption. Start narrow (vendor terms, MSA, SoW) and expand in v2.

ERP Integration (SAP and Oracle). Effort: **M (6–8 weeks per system).** Risk: Each ERP has custom GL mapping and approval rules; one-size-fits-all extract-and-sync fails in pilot. Can skip?: **Partially.** Launch with manual GL export and CSV upload for v1; add native SAP/Oracle connectors by Q4 once the negotiation engine is validated. Defer Workday, NetSuite, and others to v2.

Procurement Independence Assumption (GC override rate <20%). Effort: **L to validate (2–3 customer interviews in weeks 1–2).** Risk: **Critical.** If GC override rate exceeds 30–40%, the organizational transformation (70–80% independent procurement) collapses, and the product becomes a visibility tool, not a decision accelerator. Can skip?: **No.** Validate in a two to four-week pilot with one customer before scaling GTM. This single assumption drives pricing, messaging, and revenue model.

Governance and Audit Logging. Effort: **S (3–4 weeks).** Risk: Enterprise compliance teams require 95%+ logging accuracy; gaps trigger sales pushback. DocuSign already has audit frameworks; reuse them. Can skip?: **Partially.** Ship basic logging in v1; defer SOX-compliant and FedRAMP-enhanced audit trails to v2.

**Non-Negotiable for v1 vs. Cut from v1**

Non-Negotiable: AI playbook execution engine, redline tracking, email/DocuSign integration, risk flags for >$1M contracts, clean procurement operator interface.

Cut from v1: 50-playbook library (start at 8–10), full ERP suite (SAP/Oracle only), advanced policy guardrails, comprehensive benchmarking (three to five terms only), autonomous agentic execution.

Gray Zone: Hard guardrails (GC blocks non-compliant terms) versus soft warnings (flags, allows override) is a critical decision affecting adoption. Financial GL extraction as must-have versus v2 feature—recommend pilot validation first before committing engineering.

**Sources**

- https://www.linkedin.com/pulse/when-code-gets-cheap-what-comes-after-saas-sean-o-neill-kfsve/ (Value Stack and moat disruption; build vs. buy framing)
- https://www.linkedin.com/pulse/build-vs-buy-make-beer-taste-better-sean-o-neill/ (Build vs. buy strategic decisions)
- IDEO Desirability/Feasibility/Viability framework: https://designthinking.ideo.com (risk assessment structure)
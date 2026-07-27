**Gap Executive Summary**

The press release vision describes a mature, two-sided AI negotiation platform with proven counterparty network effects, 90%+ AI clause recall, and $75-150M ARR by Year 2. DocuSign today has an e-signature execution layer and a mid-tier CLM product (SpringCM) with undisclosed, likely limited ARR - no production-grade AI redlining workspace, no counterparty collaboration layer, and no validated guest-link onboarding motion. The gap is significant but not unbridgeable: the install base and trust infrastructure are genuine assets; the missing components are product depth, AI accuracy, and proof of two-sided adoption. The critical path runs through one gate: frictionless counterparty onboarding. Everything else in the vision is secondary until that is proven.

**Minimum Sellable Product**

The MSP is a single-sided AI contract review workspace for existing DocuSign e-signature customers. Applying IDEO's Desirability/Feasibility/Viability lens: desirability is validated (Legal Ops Directors will pay to cut a 23-day redline cycle in half); viability at est $15K-$25K ACV is credible; feasibility - specifically achieving 90%+ AI recall on indemnification and IP clauses without legal corpus fine-tuning - is the highest-risk dimension and the one to solve first.

In scope for MSP: AI clause flagging at 90%+ recall on liability, indemnification, and IP; a pre-built playbook library configurable without professional services; version-controlled redline tracking with full audit trail; one-click e-signature handoff.

Explicitly out: counterparty collaboration workspace, cross-client clause benchmarking, acquisition-dependent AI legal reasoning (Spellbook/Lexi), custom enterprise playbook builds. The two-sided vision is the Year 2 story, not the Year 1 sale.

**Effort and Risk for Critical Gaps**

**AI Clause Recall at 90%+ (Effort: L)**
Key risk: achieving 90%+ aggregate recall while holding false-negative rate below 5% on high-stakes clauses requires a large labeled legal corpus and domain fine-tuning. General-purpose LLMs plateau at 80-85% recall, below the GC trust threshold. Can we launch v1 without closing this gap? No. Below 90% recall, outside counsel review is not displaced and the primary ROI claim collapses. This is the non-negotiable technical gate.

**Counterparty Guest-Link Onboarding (Effort: M-L)**
Key risk: even a frictionless link fails if counterparty IT or legal policy blocks external collaboration tools. The friction is organizational, not only UX. Can we launch v1 without this? Yes - the MSP is single-sided. But v2 depends entirely on this motion. Build the technical foundation in v1 to avoid a rebuild; defer live two-sided collaboration to v2.

**Self-Serve Playbook Configuration (Effort: M)**
Key risk: if playbook setup requires DocuSign professional services, mid-market buyers at est $15K-$25K ACV will not convert - implementation cost exceeds first-year value. Can we launch v1 without this? Partially: a pre-built library of 20-30 standard commercial clause types covers most mid-market use cases. Full custom configuration waits for v2.

**Non-Negotiable for v1 / Cut from v1 / Gray Zone**

**Non-Negotiable for v1:** 90%+ AI clause recall on high-stakes clause types; pre-built playbook library requiring no professional services; version-controlled audit trail; one-click e-signature handoff; guest-link architecture built in v1 even if counterparty collaboration is not yet live (avoids a structural rebuild for v2).

**Cut from v1:** Two-sided counterparty collaboration workspace; cross-client clause benchmarking; acquisition-dependent legal AI reasoning; custom enterprise playbook builds; ERP and HRIS webhook integration.

**Gray Zone:** Basic Salesforce CRM integration - the Okoye (VP Commercial Ops) persona will request it in pilots, and including it unlocks the $900M commercial SAM earlier. M effort, material scope risk. Team should decide before beta commitments.

**Gap Analysis Table**

| Press Release Claim | Current Reality | Gap Severity | Action Required |
|---|---|---|---|
| 90%+ AI clause recall; under 5% false-negative on indemnification and IP | No production AI redlining product confirmed in public filings or DocuSign product pages | Critical | Build: domain fine-tuning on labeled legal corpus; data acquisition is the long pole |
| Frictionless counterparty guest-link; zero IT approval required | IAM announced 2024; no public evidence of live two-sided negotiation workspace | Critical | Build v1 architecture; defer live counterparty collaboration to v2 pending prototype validation |
| Pre-built playbook; self-serve configuration; no professional services | SpringCM CLM historically required implementation; no confirmed self-serve CLM motion | Major | Build: 20-30 standard commercial clause library; professional services dependency must be eliminated for mid-market ACV |
| est $20-40M ARR Year 1 from install base cross-sell | CLM ARR undisclosed; limited cross-sell motion at scale confirmed | Major | Build GTM: pilot pricing, e-signature-to-IAM upsell triggers, CSM playbook |

**Sources**

- [IDEO Design Thinking - Desirability/Feasibility/Viability](https://designthinking.ideo.com) - framework applied to MSP risk assessment
- [DocuSign FY2025 Investor Relations](https://investor.docusign.com) - CLM revenue undisclosed; subscription mix basis
- [DocuSign IAM](https://www.docusign.com/products/intelligent-agreement-management) - current product state reference
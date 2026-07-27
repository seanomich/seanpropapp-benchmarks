**Persona Selection Rationale**

Based on budget authority and pain intensity, the following five personas are prioritized for JTBD analysis:

1. **CLO/General Counsel** - Tier H fit (5), largest addressable segment ($1.8–$2.2B), direct budget holder, existing DocuSign relationship; time-to-value and compliance drivers align with core initiative
2. **VP/Director Procurement** - Tier H fit (4), high-volume segment ($1.5–$2.0B), separate procurement GTM required; deal velocity and SLA protection are distinct from legal use case
3. **Legal Operations Manager** - Tier M adoption driver, gatekeeps routing decisions, daily workflow ownership; identifies implementation blockers and multiplies senior counsel capacity
4. **Integration Engineer/Contract AI Builder** - Emerging (12-month influence), critical for ecosystem moat; API defensibility and build-vs-buy risk are material to long-term TAM capture
5. **M&A/Corp Dev Director** - Tier H buying office, highest ACV ($50–$100K), most acute pain (deal-breaking terms must surface early); shortest switching-trigger timeline (deal-by-deal ROI visible)

---

**JTBD Analysis Table**

| Persona | Primary JTBD ("When I... I want to... so I can...") | Emotional/Social JTBD | Current Workaround | Switching Trigger |
|---------|------|------|------|------|
| **CLO/General Counsel** | When managing 100+ contracts annually, I want to flag deviations from approved terms before negotiation so I can reduce legal risk and meet compliance without expanding team | Anxiety about hidden risks slipping through; want to be seen as strategic business partner, not bottleneck | Manual review + junior counsel + outside counsel for complex deals | Post-M&A consolidation forces tool consolidation; compliance audit reveals missed risks |
| **VP/Director Procurement** | When running 50–100+ supplier negotiations annually, I want visibility into SLA violations and non-standard language before negotiation so I can close deals 15–20% faster | Pressure to accelerate velocity without sacrificing risk; want to be seen as data-driven, not risk-averse | Procurement platforms (Coupa, Ariba) + manual term checklist + team spot-checks | Procurement platform lacks deal intelligence; team capacity bottleneck slows closes |
| **Legal Operations Manager** | When managing contract intake and routing, I want to auto-categorize and flag high-risk documents before attorney review so I can unblock triage bottlenecks and free senior lawyers for negotiation | Frustration with repetitive manual triage consuming skilled lawyer time; want to be seen as efficient operations multiplier | Contract management system + manual email triage + junior staff screening + Slack routing | Legal team queue backs up; SLAs at risk; scaling without new hires required |
| **Integration Engineer** | When connecting contracts into existing legal operations stack, I want a clean REST/GraphQL API to surface negotiation data into Salesforce, NetSuite, or custom systems so I can avoid building duplicate AI layers or accepting vendor lock-in | Professional satisfaction from seamless integrations; want to be seen as vendor-neutral architecture evaluator | Custom scripts, webhooks, manual exports; in-house LLM pilots; point-tool integrations | Closed or expensive DocuSign API forces in-house build; open API + SOC2 + usage-based pricing enables adoption |
| **M&A/Corp Dev Director** | When closing $500M+ acquisitions, I want AI to surface deal-breaking terms and precedent comparisons in first pass so I can compress legal due diligence 2–3 weeks | Deal-making urgency (time = money); want to be seen as strategic dealmaker, not compliance burden | Inside counsel + external law firms + manual deal playbooks and precedent databases | External law firm costs exceed budget; deal timelines compress; competitors close 3–4 weeks faster |

---

**Agentic/Integration Note**

The Integration Engineer persona signals a critical API requirement: if AI Contract Negotiation Workspace cannot be accessed programmatically (REST API, GraphQL, webhooks, real-time sync), adoption risk is severe. Enterprise legal ops teams run on Salesforce, NetSuite, Workday, and custom workflows. If DocuSign forces the AI workspace through UI only, in-house LLM buildout becomes the default workaround, especially among Fortune 500s already experimenting with Claude/GPT-4 on contract review. Robust API + transparent pricing + SOC2 tips toward acquisition; closed API tips toward build in-house. This is a 12-month competitive inflection for TAM capture.

---

**Critical Assessment**

The initiative addresses materially different jobs for different personas, creating bundling risk. CLO and Legal Ops want risk standardization and compliance; VP Procurement wants speed and term protection; M&A wants speed and deal intelligence. Stated procurement interest in "term comparison" masks a SAY/DO gap: procurement teams' actual behavior (Ariba/Coupa adoption rates) shows they prioritize workflow orchestration and speed over term intelligence. Switching triggers are sharpest for M&A (immediate deal-by-deal ROI and high ACV) and Legal Ops (acute capacity crisis), weakest for VP Procurement (entrenched procurement platforms) and Integration Engineer (build-vs-buy risk is high). Success depends on executing product-market fit in the legal segment by Q4 2025 before attempting to reposition for procurement, where Ironclad is already delivering term comparison and deal benchmarking as core value prop.

---

**Sources**

- Clayton Christensen's Jobs to Be Done framework: https://hbr.org/2016/09/know-your-customers-jobs-to-be-done
- Prior modules: ICP Digest, Initial Framing, Market Sizing & TAM
**Selected Personas for JTBD Deep Dive**

Five personas selected from the ICP module, ranked by budget significance and pain intensity:

1. **General Counsel / CLO** (Buying Office) - Controls the largest enterprise deal size ($200K-$500K ARR); ultimate legal AI decision-maker
2. **VP Revenue Operations** (Buying Office) - Most accessible beachhead; highest product-fit score (5/5); anchors the mid-market commercial segment
3. **In-House Contract Counsel** (User) - Daily power user; AI-assisted redlining is the core functional value proposition
4. **Sales / Contract Operations Analyst** (User) - Workflow visibility pain is acute, measurable, and high-frequency
5. **LegalTech Integration Engineer** (Emerging/Agentic) - API surface requirements; critical to the platform defensibility thesis for investors

**JTBD Analysis Table**

| Persona | Primary JTBD ("When I... I want to... so I can...") | Emotional/Social JTBD | Current Workaround | Switching Trigger |
|---|---|---|---|---|
| General Counsel / CLO | When I face rising contract volume with frozen headcount, I want to show AI-driven throughput gains, so I can defend the legal budget to the CFO without adding staff | Anxiety: losing risk control when volume outpaces capacity. Social: wants to be seen as a strategic business enabler, not a cost center or bottleneck | Outside counsel review plus junior attorney Word redlines plus email-based version tracking | Verified ROI data from a peer GC at a comparable firm; or a documented near-miss incident attributed to a manual redline failure |
| VP Revenue Operations | When a contract redline stalls a deal at quarter-end, I want to resolve legal markups without entering the legal queue, so I can close the quarter on plan | Anxiety: missing quota due to a process they do not control. Social: wants to be seen as operationally excellent, not the deal-slowing function | Slack escalations to legal plus Word markup email chains plus manual status tracking in Salesforce | One quarter where redline delays cost a material deal; or a peer RevOps leader demonstrating faster close velocity via AI-assisted negotiation |
| In-House Contract Counsel | When I receive third-party paper, I want to auto-compare it against our approved playbook and flag deviations, so I can focus on genuinely non-standard terms only | Anxiety: missing a buried risky clause under time pressure. Social: wants to be seen as both thorough and fast, not a bottleneck | Manual Word redlining cross-referenced against a separate playbook document; email version chains for tracking | AI that demonstrably catches deviations faster and more reliably than manual review, with a measurable reduction in review time of at least 60% |
| Sales / Contract Operations Analyst | When a contract enters negotiation, I want real-time visibility into disputed terms and current status, so I can manage deal timelines without chasing legal for updates | Anxiety: being blindsided by a delay they could not anticipate or see. Social: wants to be the person who is always on top of deal status | Ad hoc Slack status checks with legal plus manual tracking spreadsheets plus gut feel on deal health | A product that eliminates the "where are we on this contract?" Slack message entirely |
| LegalTech Integration Engineer | When I build automated contract workflows, I want a stable, versioned API for the negotiation workspace, so I can route contracts between systems without manual handoffs | Anxiety: building on a platform that changes its API surface or paywalls integrations mid-project. Social: wants credit for automating the contract stack end-to-end | Custom Salesforce flows plus Zapier workarounds plus scripts layered on top of existing DocuSign e-signature APIs | A published REST API with webhook support for negotiation events, a sandbox environment, and an enterprise SLA commitment |

**Agentic/Integration Note**

The LegalTech Integration Engineer is the gateway to the agentic workflow layer that determines DocuSign's long-term platform defensibility. Without a published, versioned negotiation workspace API, the product becomes a UI-only tool that agentic workflows bypass entirely, routing contracts through whichever CLM exposes the best programmatic surface. Harvey AI and Ironclad are already enabling early auto-redline-and-route agent workflows via API. If DocuSign cannot compete on this surface within 12-18 months, it cedes the integration layer to competitors and becomes a visual front-end while high-value workflow automation runs in a stack it does not control.

**Critical Assessment**

The five JTBD align reasonably with the negotiation workspace value proposition on the surface: AI redlining, playbook comparison, workflow visibility, and status tracking. The honest tension is that the General Counsel's most acute job is not redlining throughput but risk containment and demonstrable ROI accountability to the CFO. Faster redlines improve throughput but do not directly answer "did we miss a clause that created liability?" - the question that defines legal accountability in the enterprise. The Revenue Operations persona is the cleanest product-market fit because the job is unambiguous (close deals faster) and the switching trigger is immediate and measurable. The investor risk is that DocuSign optimizes the product for RevOps velocity and deploys the sales motion into legal organizations where the JTBD is fundamentally different, generating initial conversion followed by poor retention when the GC discovers the tool does not solve their primary risk-management job. Structured validation with sitting GC customers on what they would actually displace to pay for this is the critical test before scaling the enterprise legal sales motion.

**Sources**

JTBD Framework
- [Jobs To Be Done - Clayton Christensen, HBR](https://hbr.org/2016/09/know-your-customers-jobs-to-be-done) - primary JTBD framework applied throughout this module

Assumption Testing
- [Hidden Revenue Leaks - Sean O'Neill](https://www.linkedin.com/pulse/hidden-revenue-leaks-test-your-assumptions-sean-o-neill/) - framework for distinguishing validated demand from internal hypotheses, applied in the Critical Assessment

Competitive Reference (persona pain point corroboration)
- [Ironclad use cases](https://ironclad.ai) - enterprise legal and revenue operations JTBD patterns
- [Harvey AI product overview](https://harvey.ai) - agentic legal workflow and API integration patterns
- [Spellbook](https://spellbook.legal) - in-house counsel daily-use redlining behavior reference
**Gap Executive Summary**

Cursor's 2028 vision requires shipping enterprise governance infrastructure (SOC 2, HIPAA, audit logging, workspace controls, APIs) that doesn't exist today and represents 12-18 months of engineering and compliance effort. The positioning correctly identifies governance as co-equal to speed for regulated enterprises, but the product today is a speed-first individual/small-team tool with no governance layer. The critical path is SOC 2 Type II certification within 6 months (table stakes for enterprise conversations), followed by governance APIs and workspace controls within 12-15 months. Without this sequencing, Cursor remains a faster Copilot for speed-only buyers; with it, Cursor owns enterprise AI development infrastructure. Revenue targets ($50-80M ARR by 2029) are achievable only if enterprise GTM and pricing are validated by Q4 2026.

**Minimum Sellable Product (AI-Native Coding Environment)**

The MSP is Cursor's existing speed/multi-file context capabilities bundled with foundational governance that satisfies early enterprise buyers: (1) local-first data handling and secure credential management (exists), (2) basic team/workspace management with SSO and role-based access control (partial; needs build), (3) SOC 2 Type II certification pathway publicly committed with 6-month timeline (required credibility signal), (4) basic audit logging (read/write events, user attribution, exportable logs) for compliance reviews (build, 2-3 months), (5) REST API foundation for CI/CD integration (existing; expand scope). Does NOT require HIPAA, FedRAMP, full governance APIs, agent integration, or advanced compliance reporting dashboards at launch. MSP is credible for Series B-D SaaS procurement and early regulated enterprise pilots; insufficient for large enterprise standardization until governance APIs ship.

**Effort and Risk for Critical Gaps**

1. **SOC 2 Type II Certification** - T-shirt: M (6-9 months); Risk: Requires dedicated compliance resources and sustained security posture; if GitHub ships parity by Q3 2027, competitive window closes. Launch viability: Can launch v1 with "SOC 2 roadmap Q4 2026" commitment, but enterprise sales severely constrained without cert in hand.

2. **Governance APIs and Workspace Controls** - T-shirt: L (12-18 months); Risk: Complex API design; requires backend infrastructure overhaul; marketplace support burden. Launch viability: Can launch v1 with basic REST endpoints; enterprise IT deployment stalls without full API suite.

3. **Enterprise GTM and Sales Motion** - T-shirt: M (18-24 months); Risk: Sales motion unproven; enterprise sales cycles extend revenue recognition 6-12 months; CAC assumptions untested. Launch viability: v1 launches to individuals + SMBs; enterprise revenue delayed unless sales team hired by Q4 2026.

4. **HIPAA and FedRAMP Compliance** - T-shirt: XL (15-24 months); Risk: Regulatory expertise scarce; FedRAMP requires government negotiation; ROI on FedRAMP questionable for 2-3 years. Launch viability: Can cut from v1; prioritize SOC 2 + HIPAA for regulated segment expansion in v1.1.

5. **Pricing Model Validation and Enterprise Contracts** - T-shirt: M (4-6 months); Risk: Willingness to pay for governance unvalidated; freemium-to-enterprise transition is GTM risk. Launch viability: Launch v1 at $20/mo Pro + undiscounted enterprise (placeholder); finalize pricing post-customer discovery.

**What Can We Cut from v1? What's Non-Negotiable?**

**Non-Negotiable for v1:**
- Multi-file context IDE performance (core JTBD; already exists)
- Local-first data handling (architecture advantage; already exists)
- SOC 2 Type II certification roadmap with committed timeline
- Basic audit logging and team/workspace management
- REST API foundation for CI/CD integration

**Cut from v1 (defer to v1.1-v2):**
- HIPAA and FedRAMP certifications (large regulatory lift; narrow initial TAM)
- Advanced governance APIs (policy engine, model guardrails, automated enforcement)
- Agent integration framework (depends on external LLM provider maturity)
- Compliance reporting dashboards and analytics (basic CSV exports sufficient)
- Multi-region data residency and GDPR certification (focus on US first)
- Integration marketplace (pre-built connectors for CI/CD, monitoring, ticketing)

**Gray zone (team judgment call):**
- Advanced workspace governance (org-wide model restrictions) - could be v1.0 or v1.1 based on early customer demand
- Developer productivity dashboards (usage analytics, code metrics) - desirable but not load-bearing for governance story

**IDEO Desirability/Feasibility/Viability Assessment:**

**Desirability:** Exceptionally high. Series B-D SaaS and regulated enterprises express acute JTBD tension between speed and governance; Cursor's positioning directly addresses this. Governance as co-equal moat resonates in procurement interviews.

**Feasibility:** Medium-high. Core technology (multi-file context, local-first) exists. Engineering talent available for governance layer. Security/compliance team hiring feasible but non-trivial. Critical risk: GitHub ships competing governance by late 2027, compressing Cursor's window.

**Viability:** Medium risk. Enterprise pricing and WTP unvalidated (governance premium over Copilot may not sustain 2-3x). GTM motion requires sales team hiring and 18-24-month ramp. Unit economics depend on enterprise mix; path to $50-80M ARR realistic only if enterprise concentration >60% ARR by 2029.

**Gap Analysis Table**

| Press Release Vision | Current Reality | Gap Severity | Build/Buy/Partner |
|---|---|---|---|
| SOC 2 Type II, HIPAA, FedRAMP, audit logging | Zero certifications in progress | Critical | Build (SOC 2 Q4 2026; HIPAA/FedRAMP Q1-Q3 2028) |
| Governance APIs, workspace controls, policy enforcement | REST foundation exists; governance layer absent | Critical | Build (12-15 months; gates enterprise deployment) |
| Enterprise sales motion, marquee logos, procurement wins | Freemium individual/SMB model only | Critical | Build (hire sales leadership Q3 2026; ramp 18+ months) |
| Agent governance integration and API | Not started; depends on Claude/GPT maturity | Major | Partner (assumes external agent viability late 2027) |
| Enterprise unit economics, WTP, $50-80M ARR target | $0-5M ARR estimated (unconfirmed); pricing untested | Major | Validate (discovery Q3-Q4 2026; sales validation ongoing) |

**Sources**

- IDEO Design Thinking framework: https://designthinking.ideo.com
- Prior Cursor analysis modules: Positioning Statement, JTBD, Competitive Landscape, Future Press Release, Discovery & Validation Plan
- Sean O'Neill, When Code Gets Cheap, What Comes After SaaS: https://www.linkedin.com/pulse/when-code-gets-cheap-what-comes-after-saas-sean-o-neill-kfsve/ (governance as moat; commoditization risk)
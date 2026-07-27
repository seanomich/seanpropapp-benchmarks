Gap Executive Summary: The June 2028 vision (platform-grade agentic IDE, $25-50M ARR, 70K seats) versus current reality (standalone IDE, no compliance infrastructure, est $2-5M ARR, 5-10K seats) is substantial but navigable. The critical path requires: (1) sustaining multi-file differentiation 12-18 months against Copilot convergence (on track, high risk), (2) building enterprise compliance (SAML, audit, SOC 2) by Q4 2027 to unlock $50K+ deals, and (3) exposing agentic API to capture AI-native dev teams. Without execution on all three fronts, Cursor remains niche, vulnerable to incumbent pressure, and unable to reach $25M+ ARR.

**Minimum Sellable Product (MSP)**

The MSP is the minimum credible to a paying customer at mid-market scale: (1) multi-file reasoning with persistent context (current), (2) team pricing at $40-50/seat/month (current), (3) audit logging plus SAML SSO (required for enterprise approvals; NOT current), (4) SOC 2 Type II certification (required for enterprise procurement; NOT current), (5) GitHub Actions and GitLab CI/CD integration (current). This enables $10-15M revenue (10-15K team seats) and proves enterprise product-market fit without the full platform vision. Out of scope v1: governance layer, agentic API, HIPAA/FedRAMP, advanced analytics dashboard, JetBrains client.

**Critical Gaps and Effort**

**Gap 1: Enterprise Compliance Infrastructure (SAML, Audit Logging, SOC 2)**
- Effort: L (12-18 weeks, 3-5 engineers concurrent with SOC 2 audit)
- Key risk: Audit logging performance at scale (50K+ seat activity without IDE latency); SOC 2 scope creep on data retention and encryption definitions
- If unfixed: Cannot close enterprise deals; ARR ceiling drops to $8-12M vs $25M+ target; enterprise revenue contribution delayed 2-3 years

**Gap 2: Multi-File Reasoning Differentiation Durability**
- Effort: M (ongoing R&D, 2-3 engineers)
- Key risk: Copilot ships equivalent multi-file reasoning within 6-12 months; primary JTBD for 60% of ICP evaporates; competitive position reverts to UX/pricing
- If unfixed: By Q2 2027, differentiation collapses; SAM contracts 40-50%; freemium conversion drops below 2%; ARR growth flattens at $8-12M; company becomes acquirable but strategically constrained

**Gap 3: Agentic API and Ecosystem (Programmatic Access)**
- Effort: L/XL (6-9 months, 4-6 engineers including SDKs and documentation)
- Key risk: Market demand for agentic API emerges later than projected (18-24 months vs 12 months); infrastructure over-investment with low initial adoption
- If unfixed: Cannot capture AI-native dev teams (est 10-15% of SAM within 18-24mo); revenue ceiling $50-80M instead of $150M+; defensibility remains on features, not ecosystem lock-in; exit multiple caps at 4-5x instead of 6-8x

**Gap 4: Mid-Market Enterprise Motion (Sales, Support)**
- Effort: M (6-12 months hiring and operationalization; $3M/year fully loaded)
- Key risk: CAC balloons from $1.2-1.8K to $5-10K per enterprise seat; support burn (onboarding, integrations) exceeds 20% of customer revenue
- If unfixed: Cannot efficiently convert enterprise pilots to multi-year contracts; mid-market remains product-led; enterprise revenue stays below 5% of ARR

**What's Non-Negotiable for v1:** Multi-file context, team tier pricing and seat management, audit logging, SAML SSO, SOC 2 Type II, CI/CD integration, 99.5% uptime SLA, transparent LLM cost structure.

**Cut from v1:** Full governance layer and custom policies (move to v2), advanced analytics and BI dashboards (v2), agentic API (v2 subject to demand validation), JetBrains native client, self-hosted option, HIPAA/FedRAMP.

**Gray Zone (Requires Team Decision):** Support model (shared ticketing vs dedicated account managers for $100K+ annual contracts); team tier pricing ($40/seat vs $50/seat); analytics depth (basic usage reporting vs advanced funnel analytics).

**Gap Analysis Table**

| Press Release Claim | Current Reality | Severity | Action Required |
|---|---|---|---|
| Enterprise compliance (audit, SAML, SOC 2) enables $50K+ deals | No SAML, audit, or SOC 2; product-led only | Critical | Build compliance stack: 12-18 weeks, 3-5 engineers, concurrent SOC 2 audit |
| Multi-file reasoning advantage persists 12-18 months vs Copilot | Copilot multi-file roadmap unknown; assume convergence risk 6-12 months | Critical | Weekly competitive tracking; accelerate agentic differentiation research; hedge via API investment |
| Agentic API unlocks AI-native dev teams, incremental $25M+ ARR | No API; IDE-only access; no programmatic integration | Major | Defer to v2; validate market demand Q1 2027 before committing 6-9 month build |
| 70K paid seats, $25-50M ARR by June 2028 | Est 5-10K paid seats, $2-5M ARR (June 2026) | Major | Execute mid-market enterprise motion (dedicated sales + support) Q3 2026; maintain product differentiation velocity |

**IDEO Viability Assessment**

Desirability: Strong. Engineering Managers and Senior Engineers confirm multi-file reasoning plus team governance aligns with JTBD; willingness-to-pay $40-50/seat validated via ICP interviews.

Feasibility: Partial. Multi-file context and team seat management are proven. Enterprise compliance (SAML, audit, SOC 2) is standard infrastructure—feasible within timeline with 3-5 engineers. Agentic API feasible but lower priority for v1; governance layer feasible but deferred to v2.

Viability: At Risk. CAC of $1.2-1.8K is sustainable if LTV holds $8-12K over 24+ months. Viability depends on: (1) retention above 95% monthly (early cohorts show 3-5% churn; acceptable), (2) multi-file differentiation lasting 12+ months against incumbent convergence (risky; Copilot's resources immense), (3) enterprise compliance infrastructure driving 5-10x revenue uplift without proportional cost of sales (unproven; assume 40-50% sales cost ratio for $50K+ deals). If Copilot reaches multi-file feature parity within 9 months, Cursor's defensibility depends on governance layer or API lock-in being demonstrably proven by Q1 2027, or the company faces severe commoditization pricing risk.

**Critical Investor Question:** Is Cursor's differentiation defensible across 24-36 months required to scale to $25M+ ARR? Current answer: Yes, if execution proceeds on all three fronts (multi-file innovation, enterprise compliance, API ecosystem). If multi-file feature parity arrives ahead of schedule, the company's valuation and exit trajectory shift materially downward unless governance or API moats are already live.

**Sources**
- IDEO Design Thinking: https://designthinking.ideo.com
- Prior modules: Future Press Release, Discovery & Validation Plan, Competitive Landscape
- O'Neill, Sean, "When Code Gets Cheap, What Comes After SaaS?": https://www.linkedin.com/pulse/when-code-gets-cheap-what-comes-after-saas-sean-o-neill-kfsve/ (feature defensibility, moat durability under incumbent competition)
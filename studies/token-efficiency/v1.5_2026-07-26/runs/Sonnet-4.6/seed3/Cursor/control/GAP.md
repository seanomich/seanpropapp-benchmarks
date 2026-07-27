**Gap Executive Summary**

The press release describes enterprise-cleared Cursor: SOC 2 documentation, IP indemnification, a stable agent API, and auditable productivity data that survives CFO scrutiny. Today, Cursor has est $200M ARR driven by individual PLG at $20/month, without the compliance infrastructure or proprietary model flywheel described. The gap is real but not disqualifying: the current product delivers est 60-70% of the press release vision on editor experience alone. Critical path: enterprise compliance packaging and auditable productivity metrics must ship before Microsoft closes the codebase-context gap (est 12-18 months), or the enterprise valuation thesis becomes inaccessible without the architecture advantage that currently justifies it.

**Minimum Sellable Product (MSP)**

The MSP is Cursor Business tier with three additions that unlock team-level enterprise budget: (1) a packaged SOC 2 Type II report and written IP indemnification clause cleared by legal, available on request at the start of any procurement conversation; (2) an admin dashboard with usage reporting so an engineering manager can present utilization data to finance; and (3) cohort-level productivity data (onboarding time, PR cycle time) published as auditable benchmarks, not marketing claims. Agent API, proprietary models, and data residency come in v2. Without these three additions, Cursor remains a developer expense report rather than a procurement line item, regardless of product quality.

**Effort and Risk for Critical Gaps**

**SOC 2 Type II and IP Indemnification**
Effort: M. Key risk: enterprise legal teams require customization beyond a standard compliance template; a package that clears 80% of Fortune 1000 legal checklists still blocks the remaining 20%. Can we skip for v1? No. This is the single procurement gate for mid-market and enterprise; without it the MSP does not exist.

**Auditable Productivity Metrics**
Effort: S-M. Key risk: instrumented data may show weaker gains than the 30% PR cycle time and 60-70% onboarding reduction claimed in the press release; publishing weak data is worse than silence. Can we skip for v1? No for enterprise sales; yes for PLG continuation. CFO scrutiny gates every deal above the manager expense threshold.

**Stable Versioned Agent API**
Effort: M-L. Key risk: destabilizing the core editor during build, or shipping an API too limited for real CI/CD use and alienating the DevOps buyer on first contact. Can we skip for v1? Yes. Target v2 within 12 months before Claude Code permanently locks in the infrastructure layer.

**Proprietary Fine-Tuned Model**
Effort: XL. Key risk: Anthropic or OpenAI restricting API access before a substitute is ready to deploy. Can we skip for v1? Yes. This is a moat story, not a launch requirement. Reassess at 18 months with consent infrastructure in place.

**Non-Negotiable for v1 / Cut from v1 / Gray Zone**

**Non-Negotiable for v1:** SOC 2 Type II and IP indemnification documentation; admin usage dashboard; published auditable productivity benchmarks. Without all three, no enterprise deal closes above the manager expense threshold.

**Cut from v1:** Stable agent API; proprietary fine-tuned model; data residency options; consent infrastructure for the training data flywheel.

**Gray zone:** Data residency. Required for EU-regulated financial services and healthcare buyers; optional for most mid-market SaaS. Build a lightweight option if a specific enterprise deal demands it, but do not block the MSP launch on it.

**Gap Analysis Table**

| Press Release Claim | Current Reality | Gap Severity | Action Required |
|---|---|---|---|
| SOC 2 Type II, written IP indemnification, and data residency in a single procurement package | SOC 2 operational; IP indemnification gaps; no packaged enterprise contract template cleared by legal | Critical | Build: legal and compliance ops, est 6-12 months |
| Auditable PR cycle time and onboarding benchmarks that survive CFO scrutiny | Anecdotal developer reports only; no published cohort-level productivity data | Critical | Build: instrumentation and benchmark publication, est 3-6 months |
| Stable versioned agent API for CI/CD pipeline integration | No stable programmatic API; DevOps segment defaulting to Claude Code | Major | Build: cut from v1, target v2 within 12 months |
| Proprietary fine-tuned model trained on developer session data | Fully dependent on Anthropic and OpenAI; no consent or training infrastructure at scale | Major | Build: long-term moat investment, est 12-18 months |

**Sources**

- [IDEO Desirability/Feasibility/Viability](https://designthinking.ideo.com) - D/F/V framing applied to the Non-Negotiable vs. Cut from v1 classification
- [When Code Gets Cheap, What Comes After SaaS? - Sean O'Neill](https://www.linkedin.com/pulse/when-code-gets-cheap-what-comes-after-saas-sean-o-neill-kfsve/) - model flywheel moat framing and critical path timeline
- Prior module outputs (Future Press Release, Internal FAQ, Competitive Landscape, JTBD) - all gap claims derived from established analysis; no new assertions introduced
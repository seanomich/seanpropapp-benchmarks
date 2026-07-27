**Gap Executive Summary**

The press release vision assumes three capabilities Cursor does not currently have at production scale: enterprise security controls (SOC 2 Type II, SSO, and audit logs), a public API for agentic pipeline builders, and a direct enterprise sales motion with structured onboarding. The gap is significant but not existential - the individual and PLG layer is real, operational, and generating $200M+ ARR. The critical path runs through enterprise security, the single gate blocking conversion from widely-adopted individual tool to enterprise-grade platform, and the conversion required to justify the $9B valuation.

**Minimum Sellable Product (MSP)**

The MSP is a credible, enterprise-deployable AI-native coding environment - not the full press release vision, but enough to win a 50-200 seat pilot and prove expansion mechanics.

In scope for MSP: Tab autocomplete, Cmd+K, and Composer/Agent (exists); VS Code-based editor with GitHub and GitLab integration (exists); Business tier seat-based pricing with annual commitment (exists or near-complete); SOC 2 Type II certification with SSO and audit logs (required build, 12-18 months); and 3 or more validated customer case studies with behavioral cycle-time data - not marketing quotes.

Out of scope for MSP: public API, air-gapped deployment, consumption-based agentic pricing tier, full MCP suite, named CSM (customer success manager) program at scale.

The MSP is not achievable today. Enterprise security controls are the minimum threshold a 200-engineer org will clear through procurement. Without them, the product remains a prosumer tool at prosumer multiples.

**Effort and Risk for Critical Gaps**

Enterprise security stack (SOC 2 Type II, SSO, audit logs): Effort L. Risk if built: a single data incident during the certification window freezes the enterprise pipeline. Risk if not built: PLG ceiling confirmed, prosumer multiple, $9B valuation unsupportable. Cannot skip - this is the gate.

Public API with enterprise SLAs: Effort XL. Risk if built: surfaces pricing conflict with Anthropic and OpenAI as simultaneous supplier and competitor. Risk if not built: agentic pipeline builders permanently route spend to raw model APIs, bypassing Cursor. Can skip for MSP but at measurable revenue cost.

Enterprise sales motion (direct sales, CSM, 30-day onboarding): Effort M, 6-12 months hiring. Risk if not built: PLG converts individual engineers but stalls at the team level without a human enterprise conversation. Can defer but must begin hiring in parallel with security buildout - sales cycles are 60-90 days.

**What Can We Cut from v1? What's Non-Negotiable?**

Non-Negotiable for v1: Tab, Cmd+K, and Composer (exists). SOC 2 Type II plus SSO and audit logs (must build). GitHub and GitLab integration (exists). Business tier pricing with annual commitment (exists or near). Validated cycle-time data from 3 or more instrumented enterprise customers using behavioral measurement - not testimonials. Without these, no enterprise account clears procurement.

Cut from v1: Public API and consumption-based agentic tier. Air-gapped and on-prem deployment. Full MCP suite (Jira, Linear, Slack - partial is acceptable). Offshore or localized pricing. Named CSM at full scale.

Gray zone: MCP integrations (GitHub native may be achievable early; Jira and Linear can wait). Some direct sales capacity may be critical path even before security certification is complete - procurement reviews must begin before the controls exist or first-mover accounts go to Copilot by default.

**Gap Analysis Table**

| Press Release Claim | Current Reality | Gap Severity | Action Required |
|---|---|---|---|
| SOC 2 Type II, SSO, audit logs delivered | Not certified; primary enterprise procurement blocker identified across ICP, JTBD, and competitive modules | Critical | Build (L, 12-18 months) |
| Public API + consumption tier for agentic pipelines | No public API; agentic builders route spend to raw Anthropic and OpenAI APIs today | Critical | Build (XL, 12-24 months) |
| 35% ship rate validated across diverse codebases | Unvalidated; no behavioral cohort data; rests on anecdotal quotes, not instrumented pilots | Critical | Validate (instrumented pilots, 6 months) |
| MCP integrations across Jira, Linear, Slack, CI/CD | Partial; breadth and stability unconfirmed | Major | Build/Partner (M, 6-12 months) |
| Enterprise sales motion with named CSM and QBRs | PLG-only; no direct sales motion at scale | Major | Hire (M, 6-12 months) |

**Sources**

Frameworks:
- [IDEO Desirability, Feasibility, Viability](https://designthinking.ideo.com) - Internal FAQ structure applied in gap classification
- [Amazon Working Backwards](https://www.aboutamazon.com/news/workplace/working-backwards) - Press release structure used as comparison baseline

Methodology:
- [When Code Gets Cheap, What Comes After SaaS? (Sean O'Neill)](https://www.linkedin.com/pulse/when-code-gets-cheap-what-comes-after-saas-sean-o-neill-kfsve/) - Code Cost Curve framing; value concentration in workflow layer; informs API gap severity rating
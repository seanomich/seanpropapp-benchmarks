**Persona Selection Rationale**

- VP Engineering, Enterprise: Largest recurring tooling budget; owns the PLG-to-enterprise seat conversion that determines Cursor's revenue ceiling
- CTO/CIO, Enterprise: Economic co-signer above $100K; data governance stance is the single biggest unlock for regulated vertical revenue
- Staff/Senior Developer, Mid-market: Core PMF persona (5/5 fit); primary engine of viral seat expansion and team-level advocacy
- Engineering Manager, Mid-market: Translation layer between developer enthusiasm and business-case approval; controls team-level adoption decisions
- Platform/DevEx Engineer: Integration buyer for internal tooling standardization; bellwether for CI/CD embedding and internal LLM routing requirements

**JTBD Analysis**

| Persona | Primary JTBD ("When I... I want to... so I can...") | Emotional/Social JTBD | Current Workaround | Switching Trigger |
|---|---|---|---|---|
| VP Engineering, Enterprise | When I face headcount pressure, I want AI-augmented throughput so I can deliver roadmap commitments without growing headcount | Anxiety: blamed for missed delivery. Social: appearing AI-forward to board | GitHub Copilot org license; Jira velocity tracking | Security audit clears; measurable velocity uplift within 90 days |
| CTO/CIO, Enterprise | When I evaluate AI tooling for company-wide rollout, I want model output logging and data residency controls so I can satisfy CISO before approving | Anxiety: IP leakage becoming a board-level incident. Social: seen as responsible AI steward | Copilot Enterprise (Microsoft trust relationship); temporary bans on external AI tools | SOC 2 Type II plus data residency options; model provenance audit trail |
| Staff/Senior Developer | When I encounter an unfamiliar codebase, I want context-aware generation and fast search so I can move from blank-page paralysis to working code | Anxiety: being the slowest on the team. Social: recognized as the developer who ships clean, fast | GitHub Copilot chat; manual docs and Slack search; rubber-duck debugging | Noticeably faster navigation and fewer hallucinations than current Copilot experience |
| Engineering Manager, Mid-market | When I onboard a new hire or review a large PR, I want AI code summarization so I can cut ramp time and review cycles without becoming a bottleneck | Anxiety: shipping a bug because review was rushed. Social: manager whose team has low technical debt | Code review templates; Loom walkthroughs for onboarding; sprint retrospectives | Demonstrated reduction in review turnaround; fewer regressions on AI-assisted PRs |
| Platform/DevEx Engineer | When I standardize AI tooling across 50+ developers, I want configurable routing to internal LLMs and CI/CD integration so I can eliminate shadow-IT sprawl | Anxiety: owning a tool that leaks proprietary code. Social: team that shipped a secure, scalable internal platform | Individual Copilot seats; internal Cody or Sourcegraph deployment; ad-hoc policy enforcement | Mature MCP support; internal model endpoint routing; enterprise admin controls |

**Agentic/Integration Note**

Platform/DevEx Engineers require a stable, versioned API surface to route requests to internal LLMs and inject Cursor into CI/CD pipelines without manual developer intervention. Cursor's MCP support is currently early-stage and underdocumented for enterprise integrations. If this programmatic surface does not mature within 12 months, DevEx teams will default to Sourcegraph Cody or a self-hosted open-source alternative that exposes the full integration surface they require - and they will standardize the entire org on that alternative, not Cursor.

**Critical Assessment**

The JTBD analysis surfaces a structurally dangerous mismatch: Cursor's strongest product fit is with the Staff/Senior Developer persona, but purchase authority and contract value live entirely with the VP Engineering and CTO/CIO personas whose primary job is risk elimination, not velocity acceleration. The enterprise buyer's functional JTBD is to satisfy the CISO, clear legal review, and avoid a compliance incident - and Cursor currently fails this job given the absence of SOC 2 Type II certification, data residency controls, and model output logging. Developer enthusiasm can stall indefinitely at CISO review, meaning the viral PLG motion that drove est $100M ARR may not translate to $500M+ without a fundamentally different enterprise motion. A second mismatch is equally important for investors: the Engineering Manager's JTBD centers on measurable cycle-time reduction and regression prevention, but Cursor's value proposition is expressed in qualitative developer experience language rather than the sprint velocity and PR rework metrics managers use to build internal business cases. Until Cursor packages outcome metrics - not just usage data - conversion from team pilots to org-wide contracts will remain the primary revenue bottleneck.

**Sources**

JTBD framework:
- [Know Your Customers' Jobs to Be Done - Christensen, Dillon, Hall, Duncan, HBR 2016](https://hbr.org/2016/09/know-your-customers-jobs-to-be-done) - primary framework for persona job articulation and functional/emotional/social JTBD structure

Developer workflow and tooling data:
- [Stack Overflow Developer Survey 2024](https://survey.stackoverflow.co/2024/) - current workaround behavior, Copilot adoption as baseline comparator

Methodology:
- [Hidden Cost of Unusable B2B Software - Sean O'Neill](https://www.linkedin.com/pulse/hidden-cost-unusable-b2b-software-sean-o-neill-mpiue/) - enterprise UX-to-procurement gap framing applied to the buyer/user JTBD mismatch in the Critical Assessment
- [Hidden Revenue Leaks: Test Your Assumptions - Sean O'Neill](https://www.linkedin.com/pulse/hidden-revenue-leaks-test-your-assumptions-sean-o-neill/) - assumption-testing discipline applied to stated vs. revealed switching triggers
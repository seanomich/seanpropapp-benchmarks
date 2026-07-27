**ICP Definition**

Target organization: Software-first companies and tech-enabled enterprises with 10-2,000 engineers, headquartered in English-language markets and Western Europe, operating VS Code-compatible development workflows. Engineering culture is outcome-oriented and early-adopter-friendly.

Trigger events: Engineering headcount freeze requiring productivity gains from existing teams; internal developer advocacy creating bottom-up pressure; new CTO or VP Engineering evaluating the toolchain; executive "AI mandate" requiring visible deployment; budget cycle with a newly created AI tools line item.

Budget holder: CTO or VP Engineering at startups and SMBs (often also a daily user); Director of Engineering at mid-market; at enterprise, IT Security and Procurement gate approval before any VP Engineering commitment lands.

**Personas Table**

| Persona (Role, Buy Influence H/M/L) | Key Jobs and Pain Points | Cursor Fit (1-5) |
|---|---|---|
| VP / Director of Engineering, Mid-Market to Enterprise (H) | Ship faster with flat headcount; justify AI tool spend to CFO; reduce new-hire ramp time. Buying Office. | 4 - strong PLG-to-contract path; governance and compliance features lag Copilot Enterprise |
| CTO / Head of Engineering, Startup / SMB (H) | Ship product faster than better-funded rivals; attract engineers with modern tooling; control burn. Buying Office and daily user. | 5 - highest-fit segment; productivity ROI is immediate and measurable at this scale |
| Senior Engineer / Tech Lead (M) | Reduce context-switching in large codebases; accelerate refactoring and boilerplate; act as team champion. Key User. | 5 - Cursor Tab and codebase-indexed chat directly address context retention pain |
| Security / IT / Procurement Lead, Enterprise (H) | Prevent code exfiltration to third-party models; enforce SSO, audit logs, data residency. Gatekeeper, not initiator. Buying Office. | 2 - Privacy Mode exists but enterprise audit trail depth lags Copilot Enterprise today |
| Individual Pro Developer, Prosumer and Early Startup (L) | Ship personal or early-stage startup code faster; stay current with AI-native workflows. Key User and demand driver. | 5 - strongest product-market fit; $20/month price point removes friction entirely |
| Developer Platform / Tooling Engineer (L) | Integrate AI coding assistance into CI/CD; build internal extensions; automate code review. Agentic/Integration User. | 3 - VS Code-compatible extension API works; native agentic orchestration API is early-stage |

**Agentic Tool Builder relevance within 12 months:** As Composer (Cursor's agent mode) matures, internal platform teams will evaluate Cursor as an orchestration layer for autonomous multi-file workflows, not just an editor. This persona is low-priority today but becomes a meaningful B2B expansion vector if Cursor ships a documented agent API and developer-facing SDK.

**Who Are We Missing?**

JetBrains ecosystem developers (est 30-35% of enterprise Java and Kotlin shops) are a blind spot: Cursor's VS Code-only architecture cannot serve them, and this cohort controls substantial enterprise budget. Data scientists and ML engineers using Jupyter-heavy workflows are underserved by IDE-centric tooling. Regulated-industry developers in financial services, healthcare, and defense face data residency and air-gap requirements that disqualify Cursor's current cloud inference model entirely. Development agencies and consultancies are overlooked volume buyers: a 200-person agency buying Business-tier seats is economically equivalent to a mid-market enterprise account with faster sales cycles. If the ICP remains narrowly defined as VS Code-native product engineers, Cursor leaves meaningful SAM untouched.

**Sources**

- [SlashData Developer Nation 2023](https://www.slashdata.co/developer-economics/) - developer population and tool preference segmentation
- [Cursor pricing and product](https://cursor.com) - tier definitions and feature scope informing fit scores
- [GitHub Copilot Enterprise](https://github.com/features/copilot) - enterprise governance feature benchmarking for fit gap assessment
- [JetBrains Developer Ecosystem Survey 2023](https://www.jetbrains.com/lp/devecosystem-2023/) - IDE market share estimates for blind-spot sizing
**Persona Selection (Top 5 for JTBD Deep Dive)**

| Persona | Rationale |
|---------|-----------|
| **Startup/Scaleup CTO** (Buying Office + Key User) | Largest addressable budget pool within Cursor's beachhead; direct buyer-user alignment; highest Cursor fit score (5/5); no procurement friction |
| **Enterprise VP Engineering** (Buying Office) | Second required Buying Office persona; controls adoption gates at scale; represents $150–$250M enterprise segment despite current Cursor infrastructure gaps |
| **Senior Engineer / Tech Lead** (Key User) | Primary daily user and internal advocate; influences tool adoption bottom-up in startups; highest likelihood to drive peer adoption and word-of-mouth |
| **Individual Developer / Freelancer** (Consumer) | Highest volume segment (5–8M addressable); freemium-to-paid conversion lever; drives network effects and community reputation |
| **AI/ML Engineer & Agent Builder** (Agentic/Integration User) | Emerging strategic persona with 12-month TAM expansion potential; represents agent-driven code generation and multi-agent workflows; shapes API roadmap priorities |

---

**JTBD Analysis Table**

| Persona | Primary JTBD | Emotional/Social JTBD | Current Workaround | Switching Trigger |
|---------|--------------|----------------------|-------------------|-------------------|
| **Startup/Scaleup CTO** | When my team is growing rapidly, I want to maximize output per engineer, so I can reach product-market fit while staying capital efficient | Forward-thinking technical leader who makes bold tooling bets; anxiety about platform lock-in or vendor discontinuation | VS Code + Copilot; internal code generation scripts; manual code review + pair programming | Demonstrated 20%+ velocity gains over 3+ months; peer adoption among competing Series A-B startups; transparent security model |
| **Enterprise VP Engineering** | When I'm accountable for engineer productivity across teams, I want tooling with centralized governance and audit compliance, so I can justify spend to CFO and pass compliance reviews | Risk-aware leader who balances innovation with enterprise discipline; anxiety about security incidents or compliance violations blamed on tool choice | VS Code + enterprise Copilot with SSO/audit logs; staged rollouts; in-house governance layers | Cursor achieves SOC2/FedRAMP; SSO integration; audit trail parity with incumbent tools; case studies from Fortune 500 users |
| **Senior Engineer / Tech Lead** | When switching context between features, I want AI that understands my full codebase and stays in-editor, so I can maintain flow state and ship faster | Craftsperson who uses tools effectively; anxiety about junior devs overtaking them via better AI prompting skills | VS Code + Copilot; ChatGPT in second window; manual codebase searching; asking junior devs to curate context | Cursor's multi-file indexing proves reliably more accurate than competitors after 3+ months of daily use; zero degradation in code review cycle time |
| **Individual Developer / Freelancer** | When I'm building side projects with tight timelines, I want affordable, immediately productive AI coding, so I can ship more and increase billable output | Modern, efficient developer; anxiety about tool costs ($200+/month) squeezing margins on low-budget projects | Free VS Code + Copilot trial cycling; ChatGPT; slower build cycles; open-source tools | Cursor Pro at $20/month + generous free tier; payback demonstrable within 6 months; positive ROI on side project timeline compression |
| **AI/ML Engineer & Agent Builder** | When building multi-agent systems that generate code, I want to integrate Cursor's AI via stable APIs and retrieve company codebase context, so I can build reasoning agents and accelerate training loops | Cutting-edge infrastructure builder; anxiety about dependence on closed-source tooling for mission-critical workflows | Custom code retrieval via GitHub API + OpenAI; internal VSCode extensions; Continue.dev for local-first workflows | Cursor releases documented, stable code context APIs; published SLA and deprecation policy; embedding-friendly architecture for custom applications |

---

**Agentic/Integration Note**

The AI/ML Engineer persona reveals a critical product gap: Cursor is editor-native, not API-first for programmatic integration. Without stable, documented APIs for code context retrieval and generation, Cursor cannot serve agent builders or CI/CD automation. As AI agents shift from user-facing (Cursor's current design) to infrastructure-embedded (multi-agent systems, code generation services), the lack of API surface will limit enterprise adoption within 12-24 months. This is a strategic decision point: ship APIs and SDKs, or cede the agent-builder segment to API-first competitors like Continue.dev.

---

**Critical Assessment**

Cursor is solving the *right problem* for 60% of these personas (CTO, Senior Engineer, Individual Developer) — in-editor flow state and velocity — but misses the *primary job* for 40% (Enterprise VP, AI/ML Engineer). For Enterprise VP, the real constraint is not velocity; it's governance, audit trails, and compliance. Cursor's superior UX does not solve this. For AI/ML Engineer, the primary job is programmatic integration, not better in-editor experience. These are not secondary concerns; they represent $150–$250M of TAM (enterprise) and an emerging revenue stream (agent infrastructure). A well-resourced competitor could fork the UX, build the missing governance layers, ship APIs, and capture these segments within 18-24 months. Cursor's sustainable moat depends on fixing these gaps, not just maintaining UX superiority.

---

**Sources**

- Clayton M. Christensen, "Know Your Customers' Jobs to Be Done," Harvard Business Review, Sept. 2016 — foundational JTBD framework
- GitHub State of the Octoverse (2024) — tool adoption and spend patterns by developer segment
- IDC Worldwide Developer Population and Demographics (2024) — segment sizing and budget distribution
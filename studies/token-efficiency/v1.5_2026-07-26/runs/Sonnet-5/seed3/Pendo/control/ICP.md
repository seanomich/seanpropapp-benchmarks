**ICP Definition**

Ideal target: mid-market to enterprise SaaS companies (500-5,000 employees) with both a formal product management function and a mature CI/CD engineering practice, i.e., organizations already running progressive delivery, not just ad hoc feature flags. Geography: North America and Western Europe, mirroring both companies' current install bases. Maturity signal: existing PLG or continuous-delivery motion (per Initial Framing's business model classification). Trigger events: a platform-engineering reorg that consolidates tooling budgets, a failed or costly experimentation stack (Optimizely/Split migration pain), or a new CPO/VP Engineering mandating a unified "ship and measure" workflow. Budget holder: this is the central open question, addressed below.

**Personas Table**

| Persona (Role, Buy Influence) | Key Jobs & Pain Points | Pendo Fit (1-5) |
|---|---|---|
| VP Product / CPO (Buying Office, H) | Owns product experience budget; wants adoption and retention data tied to feature rollout decisions; currently buys Pendo, not LaunchDarkly | 5 - existing champion, but must be sold on engineering-tool adjacency |
| VP Engineering / Platform Lead (Buying Office, H) | Owns delivery-pipeline and reliability budget; cares about kill-switch safety and deployment velocity, not user analytics | 2 - different budget line; unproven this persona values Pendo's layer |
| Product Manager (Key User, M) | Wants to see feature-flag rollout impact on usage/NPS in one place instead of stitching Pendo and LaunchDarkly dashboards manually | 5 - direct workflow pain this combination solves |
| Platform/DevOps Engineer (Key User, M) | Manages flag lifecycle, targeting rules, and rollback; skeptical of "product" tooling encroaching on engineering infra | 2 - low natural affinity to Pendo brand |
| Integration/Platform Engineer (Agentic/Integration, M) | Builds CI/CD and internal tooling that call flag and analytics APIs programmatically; increasingly scripting flag creation via AI coding agents | 3 - depends heavily on API parity post-merger |
| Compliance/Risk Officer, regulated enterprise (Buying Office adjacency, L) | Needs audit trails on who saw which feature version; values combined governance story but is a slow, low-accessibility segment per TAM analysis | 3 - relevant only to the smallest, hardest segment |

**Buying office adjacency:** These are not the same budget holder today. Pendo sells to product/CX budgets; LaunchDarkly sells to engineering/platform budgets. This is a real cross-sell risk, not a given synergy: the TAM analysis's 10-20% attach-rate assumption presumes budget-holder overlap that is unvalidated. If CPOs and VPs of Engineering report to different executives with separate tooling budgets, the deal's core cross-sell thesis weakens materially.

**Agentic Tool Builder relevance (12 months):** Rising but early. Developers increasingly use AI coding agents to scaffold CI/CD and flag logic; whoever exposes the cleanest combined API (flag state plus usage telemetry) becomes the default target for agent-generated integrations. This favors early investment in a unified API/SDK, not a differentiated feature today.

**Who Are We Missing?**

The current persona set assumes product and engineering leaders will co-buy. We may be missing the actual economic buyer in many accounts: a CTO or CIO who consolidates *all* tooling spend, treating this as a vendor-count reduction decision rather than a capability decision, favoring whichever vendor offers the biggest bundle discount over best-of-breed fit.
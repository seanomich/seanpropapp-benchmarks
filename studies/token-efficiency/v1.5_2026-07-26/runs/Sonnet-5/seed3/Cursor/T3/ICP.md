**ICP Definition**

- Target org: cloud-native, VS Code-compatible engineering organizations (any industry) already permitting external LLM API access; ranges from 50-person scale-ups to 5,000+ engineer enterprises; English-first, globally distributed.
- Trigger events: engineering leadership mandate to boost velocity/reduce headcount growth, a competitor or portfolio company publicizing AI-coding gains, GitHub Copilot Enterprise renewal creating a bake-off moment, or a new CTO/VP Eng wanting a visible productivity initiative.
- Budget holder: VP Engineering/CTO for enterprise and mid-market contracts; individual developer's own card for Pro tier (self-serve, no formal budget holder).

**Personas Table**

| Persona (Role, Buy Influence H/M/L) | Key Jobs & Pain Points | Cursor Fit (1-5) |
|---|---|---|
| CTO/VP Engineering (Buying Office, H) | Job: justify AI tooling spend to board, cut cycle time. Pain: vendor consolidation pressure, proving ROI beyond anecdote. | 4 - strong ROI narrative, but competes with Copilot's Microsoft/GitHub Enterprise bundling for the same budget line. |
| Platform/DevEx Lead (Buying Office-adjacent, H) | Job: standardize tooling across teams, reduce IDE fragmentation. Pain: security vetting overhead, migration cost from JetBrains-only shops. | 4 - IDE-agnostic positioning is a genuine hook, but requires active migration effort. |
| Staff/Senior Engineer or Team Lead (Key User, M) | Job: ship faster, offload boilerplate/debugging. Pain: trusting agent-generated code, added review burden. | 5 - core daily-use persona; direct product-market fit. |
| Individual Developer/Prosumer (Key User, self-serve, H revenue significance per TAM) | Job: personal productivity, skill growth. Pain: price sensitivity against free Copilot individual tier. | 4 - strong bottom-up adoption engine, but easily churns to free alternatives on price. |
| Security/IT Procurement/Compliance (Buying Office gatekeeper, H) | Job: vet data handling, SSO, code IP exposure. Pain: third-party model-API dependency, data residency uncertainty. | 2 - weakest fit; Cursor's reliance on external LLM providers (flagged in prior module) raises unresolved compliance questions. |
| Agentic/Integration Engineer (Agentic/Integration User, M, emerging) | Job: embed agent mode into CI/CD, build custom automation via API/CLI. Pain: immature headless/agentic API surface versus code-first competitors. | 3 - nascent today; the "Agentic Tool Builder" persona (engineers wiring Cursor into automated pipelines rather than an IDE) is plausible within 12 months as agent-mode adoption matures, but is unproven at scale and depends on Cursor investing in programmatic interfaces rather than IDE UX alone. |

**Who Are We Missing?**

The current frame assumes "developer" as the unit of analysis, consistent with the 27-30M professional-developer TAM base. This likely undercounts two adjacent segments: (1) open-source maintainers and technical influencers, who drive bottom-up credibility and word-of-mouth but generate little direct revenue, and (2) adjacent technical roles (data scientists, ML engineers, QA/SDETs, technical PMs) increasingly writing or modifying code via natural-language interfaces, expanding the addressable base beyond narrow "software developer" definitions. Internally, security/compliance gatekeepers may function as blockers, not just approvers: if Microsoft bundles Copilot into existing Microsoft 365/GitHub Enterprise agreements at near-zero marginal cost, procurement may reject a second AI-coding line item regardless of engineer preference, an internal-resistance risk analogous to IT standardization fights in other SaaS categories.

**Sources**

- Prior module outputs (Market Sizing & TAM; Initial Framing) used directly for segment prioritization and unverified-figures flags; no new external sources consulted this module.
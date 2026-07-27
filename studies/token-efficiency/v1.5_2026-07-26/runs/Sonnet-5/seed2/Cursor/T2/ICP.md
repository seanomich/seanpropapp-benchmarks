**ICP Definition**

Target organization: software/tech companies and digitally mature non-tech enterprises (fintech, e-commerce, SaaS-consuming firms) with est 50-2,000+ engineers, VS Code-compatible workflows, and cloud SaaS-comfortable procurement, concentrated in North America, Western Europe, and urban Asia-Pacific tech hubs. These map to the two largest TAM pools from Prompt 2 (est $1.5-2.5B software/tech; est $1-1.5B digitally mature enterprise).

Trigger events: board/CEO mandates to demonstrate measurable AI productivity gains; competitive pressure once peer engineering orgs adopt Copilot or Cursor; legacy modernization or large refactor projects needing velocity; new-hire onboarding cycles where AI tooling shortens ramp time.

Budget holder: VP Engineering/CTO controls Business/Enterprise tier contracts; individual developers or team leads drive Pro-tier land via expensed self-serve, later escalating to centralized procurement as usage scales.

**Personas Table**

| Persona (Role, Buy Influence H/M/L) | Key Jobs & Pain Points | Cursor Fit (1-5) |
|---|---|---|
| VP Engineering / CTO (Buying Office, H) | Prove AI ROI to the board, standardize tooling, control spend and security exposure | 4 - strong enterprise-tier fit, weaker on ROI/admin analytics maturity |
| Engineering Manager / Team Lead (Buying Office adjacent, M) | Ship faster, reduce PR review load, contain usage-billing overage | 4 - strong daily value, approval authority usually sits above this role |
| Individual Software Engineer (Key User, H via bottom-up adoption) | Reduce boilerplate, faster iteration, trust agentic multi-file edits | 5 - primary product-market fit driver, per prosumer TAM segment |
| Security / Platform Engineer (Buying Office gatekeeper, H for regulated) | SSO, compliance certification, data residency, audit logging | 3 - binding constraint on the regulated/on-prem TAM pool (est $0.5-1B, currently "Low" accessibility) |
| Agentic/Integration Developer (API/CI builder, M) | Embed agent execution in CI/CD, automate review and test generation programmatically | 3 - editor-first product, thinner API surface than CLI-native Tier 3 rivals |
| Indie/Prosumer Developer (Key User, L per-seat but high volume) | Personal productivity, learning, side projects | 4 - low-friction entry point, most price-sensitive and highest churn risk |

The "Agentic Tool Builder" persona (engineers wiring Cursor's Agent mode into internal pipelines rather than using it interactively) is nascent but rising: within 12 months this group will likely determine whether Cursor is judged as an IDE or as commoditized infrastructure. Cursor's current UX-centric design advantages the interactive persona; if it doesn't expose stronger programmatic hooks, this persona defects to Claude Code, Codex CLI, or in-house agent wrappers, none of which need Cursor's editor shell.

**Who Are We Missing?**

Two segments are underweighted. First, technical program managers or portfolio-level tooling owners at PE-backed portfolio companies consolidating dev-tool spend across portcos, a buying-office variant distinct from single-company VP Engineering, relevant given the investor lens on this analysis. Second, internal platform teams building internal developer platforms (IDPs) who may standardize on embedded model APIs rather than a branded editor, disintermediating Cursor's buying office entirely. More fundamentally, the assumption that an "editor" buying office persists may be too narrow: if individual developers increasingly expense Tier 3 CLI agents directly (Claude Code, Codex CLI) the way they once expensed personal SaaS tools, centralized procurement control weakens, and Cursor's enterprise-tier budget-holder relationship becomes less durable than this table implies.
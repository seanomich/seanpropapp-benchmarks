**ICP Definition**
**Ideal target organization:** Digital-native software companies (SaaS, fintech, consumer internet, AI startups) with 50–5,000 engineers, cloud-first stacks, already standardized on VS Code or VS Code-compatible tooling. Geography: US, UK/EU, developed APAC where US pricing is affordable. Maturity: post-product-market-fit, scaling headcount, treating developer productivity as a board-level metric. The richest budget pool (digital-native mid-market/enterprise, $4–6B; see TAM) sits here, but access is Medium, gated on trust infrastructure.

**Trigger events:** Aggressive hiring slowdown with mandate to ship more per engineer; AI-productivity directive from CTO/board; expiring GitHub Copilot contract at renewal; a high-profile competitor publicizing AI-native velocity; security/compliance review forcing a sanctioned tool to replace shadow Cursor usage already spreading bottom-up.

**Budget holder:** VP Engineering / Head of Platform or DevEx for mid-market; CTO or CIO with security sign-off for enterprise. Note: Cursor competes for the same developer-tooling budget line as GitHub Copilot, so it is a buying-office-adjacency displacement sale, not net-new budget.

**Personas Table**

| Persona (Role, Buy Influence) | Key Jobs & Pain Points | Cursor Fit (1-5) |
|---|---|---|
| VP Engineering / DevEx Lead, digital-native enterprise (H) | Raise output per engineer; justify tooling spend with measurable velocity; standardize a sanctioned AI tool. Pain: proving ROI, seat sprawl, fragmented tools. | 4 - core revenue engine; strong velocity story, but must prove NRR and admin maturity |
| CISO / Security & Compliance Lead, regulated enterprise (H) | Approve data residency, audit logging, model controls before rollout. Pain: code leaving the boundary; no on-prem; vendor concentration on Anthropic/OpenAI. | 2 - weak fit today; gating gap until trust infra and on-prem ship |
| Individual developer / prosumer (M) | Ship faster daily; multi-file edits, agentic Composer, codebase chat. Pain: context limits, premium-call overage costs, tool switching. | 5 - product-led wedge; best-in-class daily UX drives bottom-up adoption |
| Startup founder / eng lead (H for small deal) | Equip a small team cheaply; self-serve, no procurement. Pain: budget sensitivity, price elasticity vs free Copilot/cloud bundles. | 4 - high access, fast land; small ACV, retention-dependent |
| Platform / Integration Engineer (M) | Wire Cursor into CI, internal model gateways, custom rules, MCP servers. Pain: API surface depth, governance over agent actions. | 3 - emerging strength; programmatic control still maturing |
| Agentic Tool Builder (M, rising) | Build/operate autonomous coding agents on top of the environment via APIs/MCP. Pain: orchestration, cost, audit of agent-written code. | 3 - real within 12 months; whoever owns the agent-runtime layer captures the next budget wave |

The Agentic Tool Builder is the fastest-rising persona: as model providers (Claude Code, OpenAI Codex) push agent-runtime adoption, Cursor must own this layer or be reduced to a UI shell.

**Who Are We Missing?**
Our hypothesis over-indexes on individual-developer love and may be too narrow. Overlooked: (1) Engineering-finance/FP&A as the real ROI gatekeeper at renewal, where price elasticity bites; (2) Non-VS-Code shops (JetBrains-heavy Java/enterprise) excluded by design, capping SAM; (3) Regulated/on-prem buyers ($3–4B pool) effectively unaddressed without data residency. Internal-to-buyer resistance also matters: a CISO veto or a Microsoft enterprise bundle can block adoption even where developer demand is overwhelming. The thesis risk is mistaking bottom-up enthusiasm for enterprise defensibility.

Sources:
- Prior modules: Market Sizing & TAM, Initial Framing (this analysis package) — TAM segment spend pools, persona budget prioritization, competitive set.
- Jobs To Be Done: https://hbr.org/2016/09/know-your-customers-jobs-to-be-done — persona jobs/pains framing.
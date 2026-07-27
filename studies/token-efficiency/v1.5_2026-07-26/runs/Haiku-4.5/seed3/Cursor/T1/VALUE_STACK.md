The Value Stack represents the layered ecosystem where software value is created and captured: from foundational models and cloud infrastructure through systems of record and professional services, showing who captures revenue at each layer and how AI-native coding environment disrupts that distribution.

**Current Value Chain (Pre-Scale)**

| Layer | Incumbent(s) | Annual Revenue Capture | Role in Cursor's ICP |
|---|---|---|---|
| **Foundation Models** | OpenAI (GPT-4), Anthropic (Claude), Google (Gemini) | est $5–10B combined | API fees (~$0.02–0.05/1K tokens); unavoidable cost; vendors capture pricing surplus |
| **Cloud Infrastructure** | AWS, Google Cloud, Azure | est $200B+ total; $2–5B in dev tools | Compute, storage, API hosting; commodity layer; ICP pays indirectly via model pricing |
| **Traditional IDEs & Platforms** | Microsoft (VS Code, Visual Studio), JetBrains | est $5–8B | GitHub Copilot bundling ($10–24/mo); ecosystem lock-in; controls distribution to 50M+ developers |
| **AI Coding Assistants (Cursor's Category)** | GitHub Copilot, Codeium, JetBrains AI, Cursor | est $500M–2B today; $5–10B by 2028 | Cursor: $20–40/user/mo; captures 10–15% of developer mindshare pre-scale |
| **Professional Services / Systems Integration** | Accenture, Deloitte, Cognizant, local consultancies | est $200–300B; $5–10B dev-tooling adjacent | Refactoring, migrations, architecture review; under pressure from velocity gains (commoditized services) |
| **Internal Engineering (End Customer)** | Every software-building organization | est $2.5–3.5B annual developer compensation for coding tasks | Cursor value capture: 10–25% productivity gain = averted salary ($10K–50K/developer/year); split between employee retention and headcount avoidance |

Cursor sits between Foundation Models and End Customer, capturing the productivity delta. Today, Cursor's position is fragile: it depends entirely on Claude/GPT-4 quality (supplier dominance), operates in a category dominated by Microsoft-bundled Copilot (distribution lock-in), and captures surplus only to the extent customers perceive multi-turn reasoning as worth $20–40/mo above free alternatives. The switching costs (project history, agent state) are real but shallow: if Microsoft ships equivalent multi-turn capabilities natively, Cursor's defensibility collapses.

**Code Cost Curve Impact**

The Code Cost Curve is the observed trend that the cost to produce equivalent code output halves approximately every 12 months, driven by GenAI coding tools and model-provider competition. See [When Code Gets Cheap: What Comes After SaaS?](https://www.linkedin.com/pulse/when-code-gets-cheap-what-comes-after-saas-sean-o-neill-kfsve/) for full layer-by-layer analysis.

**What Gets Cheaper for Cursor's Competitors:**
Multi-turn reasoning, semantic codebase indexing, and IDE-integrated AI become progressively cheaper to build and replicate. Microsoft (VS Code native), GitHub (Copilot), Codeium, and startups can all ship equivalent capabilities within 12–18 months. The specific threat: as foundational model quality improves and inference costs drop, the gap between Cursor and a competing product shrinks. Cursor's 2–3x velocity claim relies on superior Claude integration and indexing; if OpenAI ships Claude-equivalent reasoning natively in GitHub, or if open-source models close the quality gap, Cursor's feature differentiation evaporates within 18 months.

**What Gets MORE Valuable:**
Proprietary data (codebase telemetry, team velocity metrics, architecture patterns), trust infrastructure (audit logs, compliance certifications, data residency), and network effects (team coordination state, agent training history). Cursor today captures none of these. As competitors commoditize multi-turn reasoning, the winners will be those who own data-driven insights (e.g., "this team's velocity improves 40% with Cursor, measured against your Git history") or trust (e.g., "SOC2 certification, on-premise deployment, audit trails"). Cursor's current product is vulnerable to disruption because it owns no moat beyond UX and model quality.

**Timeline Pressure:**
By month 18–24 (mid-2027 to mid-2028), Microsoft will have shipped multi-turn native in VS Code/GitHub. Open-source alternatives (Llama 3.2+, Mistral, open-weights reasoning models) will have narrowed the quality gap to 10–20%. At that point, Cursor's value proposition—"superior multi-turn AI for developers"—becomes a commodity offering, and pricing power collapses unless Cursor has built defensible IP (semantic indexing, proprietary data insights, enterprise trust layer) by then. If Cursor has not shipped at least one of these by month 18, the business model is materially weaker: pricing pressure to $10–15/mo (parity with Copilot), margin compression, and eventual acqui-hire or wind-down.

**Winners and Losers (1–3 Year Horizon)**

**Winners:**
Foundation model providers (OpenAI, Anthropic) capture pricing surplus as token consumption rises. Microsoft/GitHub win via bundling and lock-in, regardless of feature parity. Professional services firms see temporary expansion (teams execute larger projects faster before internal capability matures).

**Losers:**
Junior and mid-level developers face work displacement risk: 12–24 months, AI handles 30–50% of routine coding (tests, boilerplate, documentation, debugging). Wage pressure and employment scarcity in routine roles follow. Jevons Paradox may eventually reverse this (cheaper code expands product development, creating new work), but near-term displacement is real. Standalone AI coding assistants (Cursor, Codeium) face pricing pressure to $10–15/mo parity, margin collapse, and acquisition pressure unless they build moat beyond model quality.

**Cursor's Position:**
Cursor today is on the losers' trajectory without immediate action. The company has captured pricing power ($20–40/mo) based on UX and model quality, both commoditizing. To shift toward the winners' side, Cursor must own proprietary data (codebase insights, team velocity), build trust infrastructure (SOC2, audit logging, data residency), or develop an agentic API that enables third-party integration. Without one of these, Cursor is a consumer application competing on UX in an increasingly crowded market, vulnerable to bundling and commoditization.

**Jevons Paradox Assessment**

The Jevons Paradox states that as technological progress increases the efficiency of resource use, total consumption of that resource tends to increase rather than decrease (see [Jevons Paradox](https://en.wikipedia.org/wiki/Jevons_paradox)). For Cursor's market: as code becomes cheaper to produce, total demand for software increases, but does Cursor capture the surplus, or does it flow to incumbents and model providers?

Cursor sits on the **commodity-pressure side** of the spectrum. As code gets cheaper, total software-building volume increases (more MVPs, startups, internal tools), driving up demand for AI-assisted development tools. But pricing power collapses: developers expect to pay $5–10/mo, not $20–40/mo, because marginal cost to serve approaches zero.

Contrast with a **surplus-capture** player like Anthropic or OpenAI: as code gets cheaper, model providers' inference costs drop (Moore's Law on chips, optimization), but demand rises faster, maintaining pricing power and capturing productivity surplus.

Cursor's path to surplus capture requires lock-in via team state (agent training history, project coordination state, velocity metrics so embedded that switching becomes costly), vertical specialization (own a specific developer category with category-specific moats), or enterprise trust moat (become "enterprise-safe" AI coding assistant via SOC2, audit logging, on-premise deployment, capturing the $1–1.3B enterprise segment at $500K–2M/org).

Without one of these, Cursor remains a commodity product in a market that increasingly values lock-in and data over feature parity.

**Sources**
- [When Code Gets Cheap: What Comes After SaaS?](https://www.linkedin.com/pulse/when-code-gets-cheap-what-comes-after-saas-sean-o-neill-kfsve/) - Code Cost Curve framework and value stack layer analysis
- [Jevons Paradox](https://en.wikipedia.org/wiki/Jevons_paradox) - Consumption rebound effect in response to efficiency gains
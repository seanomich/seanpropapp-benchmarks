The value stack maps where value is created and captured across the developer tooling ecosystem serving Cursor's ICP, from the enterprise paying developer salaries down to the cloud infrastructure enabling every tool in the chain.

| Value Stack Layer | Cursor's Role | Current Value Capture | 24-Month Outlook |
|---|---|---|---|
| Enterprise Engineering Org (buyer) | Primary customer | Pays est $5–$15K/dev/yr in tooling; receives velocity output | Winner - more software shipped per dollar spent |
| System of Record (GitHub, GitLab) | Adjacent dependency | est $2–$3B combined ARR; code hosting, CI/CD, deep switching costs | Holds - Copilot bundling expands moat |
| AI-Native IDE / Focused Application | Current primary position | Cursor est $100M ARR; Windsurf acq. est $3B; est $20–$40/user/mo | Loser unless intelligence layer ships by month 24 |
| AI Plugin Layer (Copilot, Amazon Q) | Direct competitor | Copilot est $1B+ ARR; bundled into GitHub Enterprise; $10–$39/user/mo | Winner - distribution moat sustains pricing power |
| Foundation Model / API (Anthropic, OpenAI) | Supplier and structural threat | est $2–$5B combined revenue (2024); per-token pricing declining, volume rising | Winner - essential infrastructure, demand rising |
| Internal DevEx / Platform Teams | Distribution gatekeeper | Internal cost center; controls org-wide toolchain standardization | Holds - becomes kingmaker for enterprise standardization |
| Cloud Infrastructure (AWS, Azure, GCP) | Infrastructure dependency | $200B+ combined; est 30–40% of AI SaaS COGS | Holds - pricing declining, demand rising |

**Where Cursor sits today:** Cursor is a Focused Application play, an AI-native startup with differentiated UX built on top of commodity foundation model APIs. It is not yet a System of Record (GitHub holds that position) and not yet a System of Context (the organizational intelligence layer is unbuilt, as prior modules established). The critical question is whether Cursor can move up the stack to the System of Context layer before Copilot closes the UX gap and reprices the Focused Application layer as a commodity.

**The Code Cost Curve** is the observed trend of the cost to produce equivalent code output halving approximately every 12 months, driven by GenAI coding tools. [When Code Gets Cheap: What Comes After SaaS?](https://www.linkedin.com/pulse/when-code-gets-cheap-what-comes-after-saas-sean-o-neill-kfsve/)

**What gets cheaper for Cursor's prospects and competitors:**
1. Tab completion and inline suggestions: Copilot, Claude Code, and open-source models (StarCoder, CodeLlama) converging on parity within 12 months.
2. Single-file and basic multi-file generation: API-accessible at declining cost; no sustainable moat here.
3. Codebase Q&A and basic chat: commoditizing rapidly; available via Claude.ai, GPT-4, and local models today.
4. Boilerplate, scaffolding, and documentation: near-free within 12 months at current trajectory.

**What gets MORE valuable:**
1. Organizational context persistence: a model trained on a specific team's commit history, PR patterns, and architectural decisions cannot be replicated by switching tools; this is the only non-substitutable layer Cursor could own.
2. Enterprise compliance infrastructure: SOC 2 Type II, data residency, and model output audit logs are regulatory moats requiring 12+ months of investment that cannot be replicated quickly.
3. Procurement and trust relationships: multi-year enterprise contracts with embedded switching costs are durable regardless of underlying model capabilities.
4. Proprietary cross-client training data: if Cursor aggregates anonymized behavioral data across thousands of engineering teams, the resulting model is non-replicable by any API-dependent competitor.

**Timeline pressure:** 12 months is the window before completion and basic chat commoditize. By month 18–24, agent mode and multi-file context reach parity across Copilot, Claude Code, and open-source alternatives. If Cursor's organizational intelligence layer is not in production by month 24, the Focused Application layer reprices to est $5–$10/user/mo or gets bundled at $0 by Microsoft. The critical capability that must be in place: cross-client trained model on developer behavior, deployed with enterprise data controls.

**Winners (1–3 year horizon):** Foundation model providers (Anthropic, OpenAI) benefit from rising code volume driving API demand. GitHub and GitLab strengthen their System of Record position through Copilot bundling. Enterprises that adopt AI coding tools early accumulate a compounding velocity advantage. AI-native tools that build genuine data moats before the commoditization window closes.

**Losers (1–3 year horizon):** Point-solution AI coding tools without data moats: Tabnine (compliance ceiling limits scale), Amazon Q (no differentiation outside AWS), and Cursor itself if the intelligence layer stalls. Junior and mid-level developers face the most direct displacement pressure as output-per-developer rises; near-term wage pressure and reduced entry-level hiring are real consequences, even if expanded software demand eventually absorbs it. Legacy dev tooling vendors (static analysis, basic linters, non-AI code review) face accelerating obsolescence.

**Cursor today:** caught between. PLG momentum and est $100M ARR confirm product-market fit at the Focused Application layer. Without the intelligence layer, Cursor is structurally an API wrapper competing on UX against Microsoft's distribution moat and $0 marginal cost to 90M existing GitHub Enterprise customers.

The Jevons Paradox states that as technological progress increases the efficiency of resource use, total consumption of that resource tends to increase rather than decrease ([Jevons paradox, Wikipedia](https://en.wikipedia.org/wiki/Jevons_paradox)).

As code production costs fall, total software built expands. More applications, faster iteration cycles, new software categories that were previously uneconomic to build. Total demand for coding tools rises alongside it. The question is whether Cursor captures that surplus or whether pricing collapses as tools become interchangeable.

Today Cursor sits near the commodity-pressure end of the spectrum. Tab completion and codebase chat are substitutable; any developer can switch to Copilot, Claude Code, or an open-source alternative in a day. Demand for AI coding tools is rising, but Cursor's pricing power erodes with it unless something creates non-substitutability.

Shifting toward surplus-capture economics requires owning a layer that cannot be switched out: the organizational intelligence layer trained on a specific engineering team's behavioral and architectural history. Once an organization's institutional knowledge is embedded in Cursor's context engine, switching costs compound with every commit. Without that layer, Cursor operates like a carrier in a competitive route market: demand rises, fares compress, and the infrastructure layer (Microsoft, Anthropic) captures the surplus instead. The window to build that non-substitutable layer is 18–24 months. The build roadmap and feasibility risk are documented in prior modules; the value stack analysis confirms the strategic imperative behind them.

**Sources**

Value Stack and Code Cost Curve framework:
- [When Code Gets Cheap: What Comes After SaaS? - Sean O'Neill](https://www.linkedin.com/pulse/when-code-gets-cheap-what-comes-after-saas-sean-o-neill-kfsve/) - Code Cost Curve definition, Value Stack framework, surplus capture vs. commodity pressure spectrum

Jevons Paradox:
- [Jevons paradox - Wikipedia](https://en.wikipedia.org/wiki/Jevons_paradox) - definition and economic framing

Market data:
- [GitHub Octoverse 2024](https://github.blog/news-insights/research/the-state-of-open-source-and-ai/) - developer population and VS Code market share
- [Stack Overflow Developer Survey 2024](https://survey.stackoverflow.co/2024/) - IDE market share and AI tool adoption rates
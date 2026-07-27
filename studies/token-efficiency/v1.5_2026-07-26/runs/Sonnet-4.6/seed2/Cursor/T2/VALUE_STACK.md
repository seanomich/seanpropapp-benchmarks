The Value Stack maps where economic value is created and captured across the technology ecosystem serving engineering teams, from cloud infrastructure at the base to the enterprise buyer at the top.

| Value Stack Layer | Key Players | Value Capture Today | Cursor's Role | 24-Month Outlook |
|---|---|---|---|---|
| End Customer (Enterprise Eng. Orgs) | 4,000–5,000 enterprises globally | Pay est $300–$500/dev/yr; receive velocity and headcount leverage | Primary buyer | **Winner:** willingness-to-pay rising as AI ROI becomes measurable |
| System of Context / Codebase Intelligence | GitHub (search, Copilot); Cursor (aspirational) | GitHub dev tools: est $2B+ revenue | Target destination: proprietary codebase index as persistent intelligence layer | **Winner if moat built;** Loser if Cursor remains an API wrapper at scale |
| Focused Applications (AI-native IDEs) | Cursor, Windsurf, Amazon Q, Gemini Code Assist | est $500M–$1B combined, growing rapidly | **Current position:** category leader in AI-native IDE | Holds with compliance and flywheel; under pricing pressure without both |
| Commodity Application SaaS (bolt-on AI) | GitHub Copilot ($10–$19/seat), JetBrains AI | Copilot: est $400–$600M ARR | Primary displacement target | **Loser:** autocomplete-first architecture erodes as agentic editing becomes expected baseline |
| Horizontal Platforms (Model APIs) | Anthropic, OpenAI | est $3–$5B combined revenue | Dependency: Cursor runs on third-party APIs today | **Contested:** inference demand rising; open-source ceiling pressure at 24+ months |
| Cloud Infrastructure | AWS, Azure, GCP | est $200B+ combined | Indirect; hyperscalers could bundle AI IDEs via enterprise agreements | **Holds:** infrastructure moat durable; bundling risk real but beyond 24 months |

**Cursor's position today:** Focused Application (AI-native startup), aspiring to become a System of Context through a proprietary data flywheel built from anonymized developer usage patterns. The distance between these two positions is the central investment risk.

**Part B - Code Cost Curve Impact**

The Code Cost Curve is the observed trend of the cost to produce equivalent code output halving approximately every 12 months, driven by GenAI coding tools. ([When Code Gets Cheap: What Comes After SaaS?](https://www.linkedin.com/pulse/when-code-gets-cheap-what-comes-after-saas-sean-o-neill-kfsve/))

**What gets cheaper:** Single-file autocomplete, boilerplate generation, and standard refactoring are near-commodity now. Continue.dev plus any frontier API replicates the lower tier of Cursor's feature set at effectively zero marginal cost, and that floor is dropping.

**What gets more valuable:** Persistent, organization-specific codebase indexing trained on actual developer usage patterns within a specific organization's codebase. This is not replicable via a commodity API call - it requires sustained ingestion of proprietary behavioral data at scale. Enterprise trust infrastructure (SOC 2 Type II, HIPAA, FedRAMP, audit logs) similarly gains scarcity value as procurement scrutiny increases. Correctness benchmarks that clear the Staff/Principal Engineer veto (established in the JTBD module) become harder to fake and therefore more durable as competitive assets.

**Timeline pressure:** Cursor's multi-file agentic editing faces meaningful replication pressure within 12–18 months as Windsurf matures and Microsoft deploys engineering resources to close Copilot's multi-file gap. Without a proprietary data flywheel in production by month 18, Cursor risks commodity pricing before enterprise scale is established - the worst possible sequence.

**Part C - Winners and Losers (1-3 Year Horizon)**

**Winners:**
- **Enterprise buyers:** Declining cost per unit of code output; rising bargaining power as credible alternatives multiply. The Code Cost Curve surplus accrues primarily here, not to vendors.
- **Foundation model providers (12–18 months):** Inference demand rising faster than price compression - durable near-term position.
- **Cursor (conditional on execution):** Wins if compliance buildout and proprietary codebase intelligence are in place before the commodity tier of its features is fully replicated by incumbents.

**Losers:**
- **GitHub Copilot (as currently architected):** Autocomplete-first architecture is the highest-risk stack position as multi-file agentic editing becomes the baseline expectation. Microsoft's distribution advantage is real but cannot substitute for architectural catch-up.
- **Software engineers in low-context task roles:** The Code Cost Curve directly compresses demand for junior-level code generation and boilerplate work. Near-term wage pressure and slower headcount growth in lower-complexity roles is real and should not be obscured by optimistic aggregate demand projections. Jevons-driven demand expansion may offset this over 3–5 years; the near-term displacement is structural.
- **Cursor (if flywheel not built):** A Cursor without proprietary data is a distribution business running on commodity APIs with SaaS margin pressure. Microsoft bundling and Windsurf price competition become existential rather than manageable in this scenario.

**Part D - Jevons Paradox Assessment**

The Jevons Paradox is the economic principle stating that as technological progress increases the efficiency of resource use, total consumption of that resource tends to increase rather than decrease. ([Jevons paradox - Wikipedia](https://en.wikipedia.org/wiki/Jevons_paradox))

As AI coding tools make code cheaper to produce, total software development activity expands: more products get built, more experiments run, software penetrates categories previously too expensive to automate. Aggregate demand for developer tools rises. But Cursor currently sits closer to the commodity-pressure end of the spectrum: third-party models, limited proprietary data assets, pricing anchored by Copilot at $10–$19/seat. The Jevons demand expansion lifts every IDE equally and is not a moat in itself.

Shifting toward surplus-capture economics requires a codebase intelligence layer specific to each organization's usage patterns - one that improves continuously from team behavior and cannot be replicated by accessing the same frontier APIs. A platform that knows your codebase better than a raw model call does, and compounds that knowledge over time, creates switching costs that survive price compression. Without it, the rising tide of AI-driven software demand carries every competitor equally, and Cursor's premium erodes as alternatives multiply.

**Sources**

Value Stack and Code Cost Curve framework:
- [When Code Gets Cheap: What Comes After SaaS? - Sean O'Neill](https://www.linkedin.com/pulse/when-code-gets-cheap-what-comes-after-saas-sean-o-neill-kfsve/) - Value Stack layer analysis; Code Cost Curve definition; surplus capture vs. commodity pressure framing

Jevons Paradox:
- [Jevons paradox - Wikipedia](https://en.wikipedia.org/wiki/Jevons_paradox) - definition and economic principle

Supporting evidence (prior modules):
- [Stack Overflow Developer Survey 2024](https://survey.stackoverflow.co/2024/) - IDE market share; developer headcount by role
- [Continue.dev](https://continue.dev) - open-source alternative; commodity-tier replication signal
- Microsoft FY2024 earnings commentary - GitHub Copilot developer count and revenue signals
- TechCrunch, The Information, Bloomberg - Cursor ARR and Series B valuation (paywall; widely corroborated)
The Value Stack is a layered view of where economic value is created and captured across the technology ecosystem serving Cursor's ICP: engineering teams at software-first companies paying to produce code faster and with fewer people.

| Value Stack Layer | Current Players | Value Captured Today | 24-Month Outlook |
|---|---|---|---|
| Enterprise Software Buyer (VP Eng, CTO) | Cursor's ICP: Series B to enterprise orgs | Receives output velocity; pays $20-$2M/yr depending on scale | Winner: demand expands as code costs fall |
| System of Record / Context | GitHub (repos, PRs, CI/CD); Jira; Confluence | GitHub: est $2B+ ARR; strong pricing power via lock-in | Holds: deep workflow integration deepens with agentic tooling |
| Codebase Intelligence (AI-native) | Cursor; Codeium/Windsurf | Cursor: est $100M ARR; high growth; pricing power unproven | Holds or Wins if moat built; Loses if Copilot closes indexing gap |
| Commodity AI Autocomplete | GitHub Copilot ($10-19/seat); Amazon Q | Copilot: est $1B+ ARR run-rate (Microsoft FY2025 earnings signals) | Loser: feature parity collapses pricing within 18 months |
| Internal IT / DIY via Direct APIs | Aider; Continue.dev; Claude Code | Minimal spend today; growing as API costs fall | Winner: cheaper APIs make DIY viable for routine automation |
| Horizontal Platform (Model APIs) | Anthropic; OpenAI; Google | OpenAI: est $3.4B ARR (The Information, Dec 2024); Anthropic: est $1B+ | Winner: volume rises with adoption; some rate compression likely |
| Cloud Infrastructure | AWS; Azure; GCP | Combined cloud: $200B+ annual; AI workloads growing | Winner: AI coding increases compute consumption |

Cursor sits today as a **Focused Application (AI-native)** play. Its codebase indexing is the embryo of a System of Context moat, but it is not yet embedded in enterprise procurement, security review, or workflow infrastructure the way GitHub is. That is the 18-24 month race.

**Part B: Code Cost Curve Impact**

The Code Cost Curve is the observed trend of the cost to produce equivalent code output halving approximately every 12 months, driven by GenAI coding tools. ([When Code Gets Cheap: What Comes After SaaS?](https://www.linkedin.com/pulse/when-code-gets-cheap-what-comes-after-saas-sean-o-neill-kfsve/))

**What gets cheaper:** Single-file autocomplete, boilerplate generation, basic bug fixes, and unit test scaffolding are already near-commodity. Within 12-18 months, multi-file refactors and greenfield feature generation at the junior-developer level will be replicable via direct API calls at marginal cost. These are Cursor's current PLG entry features.

**What gets more valuable:** Whole-codebase indexing baked in at IDE-layer from day one is not replicable by bolting an API onto an existing tool. Proprietary codebase context that compounds over time (architectural history, refactor blast radius, cross-module dependency graphs) becomes more valuable as the commodity layer collapses, because context is the scarce input, not generation. Enterprise security infrastructure (SOC 2, SSO, audit logs) also appreciates: as AI-generated code proliferates at machine speed, enterprise buyers will demand audit trails.

**Timeline pressure:** Autocomplete and single-file chat commoditize within 12-18 months. If codebase indexing is not established as a compounding lock-in asset and enterprise security is not shipped by month 18, Cursor's current premium over Copilot collapses. The versioned programmatic API (Agentic Builder tier) must ship before direct model APIs absorb that buyer at commodity pricing. The critical gate is 18 months, not 36.

**Part C: Winners and Losers (1-3 Year Horizon)**

**Winners:** Foundation model providers (Anthropic, OpenAI) capture the surplus the Code Cost Curve generates across the entire stack. System of Record platforms (GitHub, Jira) deepen switching costs as agentic tools integrate more tightly with repos and CI/CD. Enterprises that adopt early gain a cost-per-feature advantage before productivity gains equalize. Cursor wins conditionally: if codebase intelligence moat is established and enterprise security ships before Copilot closes the indexing gap.

**Losers:** Commodity AI autocomplete vendors face pricing collapse as foundation models offer equivalent output at token cost. Junior and mid-level developers face real wage and employment pressure on a 1-3 year horizon as AI handles increasing proportions of ticket-level work. Near-term displacement of routine coding tasks is the honest assessment even if Jevons Paradox eventually expands total software demand. Systems integrators doing volume code delivery face margin compression as clients question SI rates for AI-generatable work.

**Where Cursor sits:** Conditionally on the winning side, inside a closing window. The technical lead (codebase indexing depth) is structural. The gap closes within 18-24 months if Copilot ships whole-codebase reasoning. Enterprise security is the execution constraint.

**Part D: Jevons Paradox Assessment**

The Jevons Paradox states that as technological progress increases the efficiency of resource use, total consumption of that resource tends to increase rather than decrease. ([Jevons paradox, Wikipedia](https://en.wikipedia.org/wiki/Jevons_paradox))

As code becomes cheaper to produce, demand for software expands: more internal tooling, more custom applications, more automation. The question is not whether demand grows but whether Cursor captures the surplus or sees pricing collapse despite rising volume.

Cursor sits closer to commodity-pressure economics today. The entry product (autocomplete, basic chat) is replicable and price-sensitive. To shift toward surplus-capture economics, three things must be true: codebase indexing becomes a compounding, client-specific asset tied to repo history; enterprise security creates procurement lock-in that persists through vendor evaluation cycles; and the Agentic Builder tier shifts pricing from per-seat to compute-inclusive, capturing a share of expanding workload rather than a fixed head count fee. Without those three, Cursor participates in rising demand but not rising prices. With them, it moves from "tool that helps developers code" to "platform that owns codebase intelligence" (a surplus-capture position).

**Sources**

Code Cost Curve and Value Stack:
- [When Code Gets Cheap: What Comes After SaaS?](https://www.linkedin.com/pulse/when-code-gets-cheap-what-comes-after-saas-sean-o-neill-kfsve/) - Value Stack framework, Code Cost Curve definition, surplus-capture vs. commodity-pressure framing

Jevons Paradox:
- [Jevons paradox, Wikipedia](https://en.wikipedia.org/wiki/Jevons_paradox) - economic principle definition

Market data:
- Microsoft FY2025 Q2/Q3 earnings commentary (Copilot ARR signals) - Microsoft Investor Relations
- OpenAI ARR est $3.4B: The Information, December 2024
- Evans Data Corporation 2023 Global Developer Population report
- Stack Overflow Developer Survey 2024
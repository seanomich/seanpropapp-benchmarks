The Value Stack maps where value is created and captured across the technology layers serving engineering organizations, from the developer's desk to the cloud infrastructure underneath, and shows which layers gain pricing power as code production costs collapse.

**Value Stack Position**

Before AI-native coding tools reached scale, the developer tooling value chain looked like this: End Customer (engineering orgs, spending est $7-13B/yr per Market Sizing module on coding tools, receiving developer productivity and faster ship cycles) sat atop a stack anchored by System of Record players (GitHub/Microsoft, owning source control and now bundling Copilot by default; Atlassian, owning issue tracking and workflow), Foundation Models (OpenAI, Anthropic, Google, capturing value via API margin on inference), and Cloud Infrastructure (AWS, Azure, GCP, capturing compute spend regardless of who wins the tooling layer). Internal IT/DIY builds and Systems Integrators played a minor role since coding assistants were commodity autocomplete, not agentic systems requiring custom integration.

Cursor enters as a Focused Application: an AI-native layer that displaces JetBrains AI Assistant and parts of Copilot's autocomplete function, while creating a new value layer (agentic multi-file editing, codebase-aware context) that did not previously exist as a purchasable product.

| Value Stack Layer | Cursor's Role | Current Value Capture | 24-Month Outlook |
|---|---|---|---|
| End Customer (engineering orgs) | Buyer | est $7-13B/yr TAM | Winner (falling cost per unit of code shipped) |
| Focused Applications (AI-native coding) | Cursor's current position | est $500M-1B ARR category-wide (directional, unverified per Initial Framing) | Holds short-term, at risk 24mo+ |
| System of Record (GitHub/source control) | Competitor via Copilot bundle | Multi-billion, Microsoft-disclosed only at segment level | Winner (distribution moat) |
| Commodity Application SaaS (autocomplete-only tools) | Adjacent, being displaced by Cursor | Shrinking | Loser |
| Horizontal Platforms/APIs | Not owned by Cursor | N/A, pass-through | Holds |
| Foundation Models (OpenAI, Anthropic, Google) | Supplier, not owned | Captures inference margin from Cursor's own spend | Winner |
| Cloud Infrastructure | Supplier | Captures compute regardless of tooling winner | Winner |

Cursor sits today as a **Focused Application**, not a System of Record and not yet a Vertical SaaS with a defensible moat. It rents its core input (models) from suppliers who can build competing UX (Claude Code, Codex CLI, per Competitive Landscape module), and it has not yet built the governance/audit layer that would let it claim System of Context status for the enterprise commit pipeline.

**Cost Curve Impact on This Proposition**

The Code Cost Curve: the cost to produce equivalent code output is observed to halve approximately every 12 months, driven by GenAI coding tools ([When Code Gets Cheap: What Comes After SaaS?](https://www.linkedin.com/pulse/when-code-gets-cheap-what-comes-after-saas-sean-o-neill-kfsve/)).

What gets cheaper: single-file autocomplete, boilerplate generation, and basic multi-file agentic editing, the exact capabilities Cursor's Tab and Composer features compete on today. Model labs shipping these natively in CLI tools (Claude Code, Codex CLI) accelerates this commoditization, per Competitive Landscape module.

What gets MORE valuable: the trust and governance layer around agentic output (audit trails, SOC2 Type II, VPC/on-prem routing), organizational context/habit lock-in once a team standardizes tooling, and cross-repo institutional memory that a stateless CLI session cannot replicate. None of these are shipped today, per Gap Analysis module.

Timeline pressure: at 12 months, autocomplete/single-file editing becomes fully commoditized pricing pressure. At 24 months, model-lab CLIs plausibly replicate Cursor's core agentic UX without an IDE wrapper, per Competitive Landscape's Medium-to-High threat rating. By 24-36 months, if SOC2 Type II, VPC/on-prem, and audit logging remain unshipped, Cursor's value proposition narrows to "convenience wrapper," a materially weaker position against Microsoft's owned distribution.

**Winners and Losers in This Market (1-3 Year Horizon)**

Winners: Foundation model providers (capture inference margin regardless of which UX wins); Microsoft/GitHub (distribution-bundled governance); engineering orgs (falling cost per shipped feature). Losers: standalone autocomplete-only tools (JetBrains AI Assistant, basic Copilot tier) as agentic UX becomes baseline expectation; and, longer-term, junior/mid-level engineering headcount as agentic tools absorb routine implementation work, a near-term labor displacement pressure that should be acknowledged directly even as Jevons-style demand expansion may offset it over 3+ years.

Cursor sits between Winner and at-risk today: strong on UX craft, weak on the governance layer that would insulate it from model-lab disintermediation. To move to the winning side, it must ship SOC2 Type II and audit infrastructure (per Gap Analysis MSP) before Microsoft or Anthropic bundle equivalent trust features into distribution they already own.

**Jevons Paradox Assessment**

The Jevons Paradox: as technology increases the efficiency of resource use, total consumption of that resource tends to rise rather than fall ([Jevons paradox](https://en.wikipedia.org/wiki/Jevons_paradox)).

As code gets cheaper, total demand for software (and for coding tools) is rising, not falling, consistent with Jevons. The open question is who captures the surplus. Cursor today sits closer to the commodity-pressure end of the spectrum: its core differentiator (agentic editing UX) is reproducible by suppliers it depends on, so rising demand does not guarantee rising pricing power. Shifting toward surplus-capture requires owning something switching-cost-heavy and hard to replicate, the governance/audit layer, organizational habit lock-in, and cross-team context, so that even as raw code generation commoditizes, Cursor remains the system organizations route agentic work through.

Sources

- [When Code Gets Cheap, What Comes After SaaS?](https://www.linkedin.com/pulse/when-code-gets-cheap-what-comes-after-saas-sean-o-neill-kfsve/) - Code Cost Curve and Value Stack framework applied throughout Parts A and B.
- [Jevons paradox (Wikipedia)](https://en.wikipedia.org/wiki/Jevons_paradox) - definition applied in Part D.
- Prior module outputs (Market Sizing & TAM, Competitive Landscape, Gap Analysis, Initial Framing) - TAM figures, threat ratings, and shipped/unshipped feature status cited directly above.
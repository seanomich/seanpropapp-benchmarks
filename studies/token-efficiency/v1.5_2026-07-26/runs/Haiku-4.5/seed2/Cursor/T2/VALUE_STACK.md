**Value Stack represents a layered view of value creation and capture in the technology ecosystem serving engineering teams - showing who creates, captures, and competes for surplus at each layer.**

**PART A - VALUE STACK POSITION**

The software development value chain today flows from infrastructure (cloud compute, model providers) through development tools (IDEs, code generation, version control) to end customers (engineering teams and enterprises). Cursor sits as a Focused Application layer - an AI-native IDE positioned directly above Foundation Models and below System of Record / architecture functions.

| Value Stack Layer | Current Participants | Value Capture / Annual Spend | Role in Cursor's Ecosystem |
|---|---|---|---|
| End Customer / Engineering Team | Startups, mid-market (20-200 eng), Enterprise | $300-500/dev annually in tool spend | Buyer of Cursor seats; captures productivity gain |
| Internal Build / DIY on LLM APIs | In-house teams using raw Claude, GPT APIs | $100K-500K internal build cost (one-time) + $50-200K annual LLM costs | Direct competitor; compresses with agent maturity |
| IDE / Development Environment | Cursor ($20/mo), GitHub Copilot ($10-20/mo bundled), JetBrains ($30-50/mo bundled) | est $2-3B annual SaaS revenue (global); high churn risk | Cursor's direct market; contested layer |
| Horizontal Platforms | VS Code (free, Microsoft), GitHub (Microsoft), JetBrains (JetBrains Group) | est $10-15B (enterprise licensing, not isolated) | Infrastructure Cursor depends on; competitive threat via bundling |
| Foundation Models | OpenAI ($0.10-0.30 cost per completion), Anthropic, Google | est $5-8B inference revenue (growing fast) | Cost structure for Cursor; OpenAI first-mover advantage limits margin |
| Cloud Infrastructure | AWS, GCP, Azure (compute for inference) | est $80-100B total (not coding-specific) | Commodity layer; no pricing power; benefits from Cursor's success |

Cursor's current position is as a standalone Focused Application within the IDE layer. It does not own Foundation Models (dependent on OpenAI/Anthropic APIs), does not own Platforms (runs on VS Code, GitHub, git), and does not reach End Customers at scale (developer-led GTM versus GitHub's enterprise bundling).

What Cursor displaces: GitHub Copilot's market share (est $300-500M annual TAM in high-GDP markets); portions of JetBrains AI Assistant adoption (especially in startup segments). What new value layer it creates: Multi-file architectural reasoning and human-AI reasoning loops for system design - services the current market perceives as gaps in bundled offerings.

**PART B - CODE COST CURVE IMPACT**

The Code Cost Curve is the observed trend that the cost to produce equivalent code output halves approximately every 12 months, driven by GenAI coding tools and improved models (see [When Code Gets Cheap: What Comes After SaaS?](https://www.linkedin.com/pulse/when-code-gets-cheap-what-comes-after-saas-sean-o-neill-kfsve/)).

As this curve compresses over the next 12-36 months:

**What gets cheaper for Cursor's prospects and competitors:** IDE feature parity (autocomplete, boilerplate generation, basic refactoring) becomes trivial to build or replicate. A mid-market engineering team can construct a 70-80% feature-equivalent IDE in est 4-8 weeks using raw Claude or GPT APIs plus an agent framework, compared to est $500K-1.5M and 16-24 weeks five years ago. GitHub Copilot's multi-file reasoning gap closes as OpenAI invests in cross-file context and semantic understanding. JetBrains AI Assistant benefits from IDE bundle switching costs but not from feature superiority. Cursor's primary claim to differentiation (25-35% accuracy advantage on multi-file reasoning) is replicable through fine-tuning, RAG over proprietary codebases, or domain-specific prompting within 12-18 months.

**What gets MORE valuable:** Proprietary telemetry data - Cursor's corpus of millions of development edits (undo/redo patterns, refactoring sequences, regression rates) becomes increasingly defensible as models improve. Cross-client benchmarking and pattern recognition enable fine-tuning competitors cannot match without Cursor's data. Developer switching costs (keyboard muscle memory, custom configurations, integrated workflows) protect pricing only if the underlying product quality does not degrade. Trust and compliance infrastructure for regulated verticals (finance, healthcare, government) becomes MORE valuable as code gets cheaper, because low-cost code must be trustworthy code. Proprietary model specialization for code reasoning (est 7B model trained on Cursor's development dataset) is defensible but requires substantial investment.

**Timeline pressure:** Cursor's moat materially weakens within 18 months if no defensibility layers are built beyond feature superiority. By month 12, GitHub Copilot's multi-file reasoning reaches 80-90% parity. By month 18, autonomous agents mature to the point where engineering teams can task an agent to build a specialized IDE in days rather than weeks, eliminating the DIY build cost barrier. By month 24, enterprise customers evaluate DIY versus Cursor and find ROI favors internal build with proprietary customization. The critical window to establish irreplaceable moats closes by Q4 2026.

**PART C - WINNERS AND LOSERS (1-3 YEAR HORIZON)**

Winners in Cursor's market:

- **Foundation Models (OpenAI, Anthropic, Google)** - Demand for inference accelerates; Cursor's success drives their revenue. Pricing power holds if multiple models exist; risk of single-vendor lock-in reduces their leverage.
- **Cloud Infrastructure (AWS, GCP, Azure)** - LLM inference at scale drives compute demand regardless of who wins the IDE layer.
- **Trust and Compliance Infrastructure providers** - As code becomes cheap and fast, audit, governance, and security become scarcer, higher-value capabilities.
- **Vertical SaaS with proprietary domain expertise** - Fintech, healthcare, regulated industries benefit from code-as-cheap but require specialized moats. Cursor gains if it positions for these verticals; loses if positioned as generic.

Losers in Cursor's market:

- **Junior and early-career developers** - Routine coding tasks (boilerplate, simple refactoring, documentation) are first to compress. Wage pressure in entry-level and mid-level development roles is material over 18-36 months. This is a real labor market displacement.
- **Generic SaaS application developers** - High-churn, low-complexity code generation becomes commoditized. CRUD-heavy feature work accelerates, reducing scarcity value.
- **IDE/editor companies without AI bets** - Any IDE that doesn't integrate AI-native reasoning becomes legacy infrastructure.
- **Cursor, if it cannot establish moats** - If multi-file reasoning reaches feature parity without proprietary switching costs or data advantages, Cursor becomes a Copilot alternative fighting on price and UX alone. At that point, GitHub's scale and bundling power dominates. Cursor's TAM compresses from $4-5B to est $300-500M (niche positioning). Revenue potential shrinks from $1-2B exit valuation to $300-500M.

Where Cursor sits today: Positioned as a Winner, but only provisionally. It holds defensibility if it locks in switching costs (platform APIs, ecosystem) by month 6-9 and develops proprietary data advantages by month 12. Without these, it transitions to Loser within 18 months.

**PART D - JEVONS PARADOX ASSESSMENT**

Jevons Paradox states that as technological progress increases the efficiency of resource use, total consumption of that resource tends to increase rather than decrease (see [Jevons paradox](https://en.wikipedia.org/wiki/Jevons_paradox)).

As code production becomes cheaper via AI-native environments, total software development will increase (more features, more services, more codebases). The question for Cursor is where it sits on the spectrum between surplus-capture economics (like a foundry - demand rises, pricing power holds because the product is essential) and commodity-pressure economics (like an airline - demand rises but pricing power collapses because the product is interchangeable).

Cursor currently sits in the middle, tilting toward commodity pressure. As code gets cheaper:

- Total demand for development tools increases (more teams, more projects)
- But pricing for generic coding assistance collapses (free or near-free becomes baseline)
- Cursor's $20/month per seat becomes defensible ONLY if it captures surplus value (architectural reasoning, system understanding, trust) that generic tools cannot

To shift toward surplus-capture economics, Cursor must become:

1. **Proprietary data moat** - Own development patterns competitors cannot access. Requires long-term commitment to anonymized dataset monetization, not just product features.
2. **Platform with switching costs** - APIs enabling third-party developers to build agents and integrations on Cursor. This creates ecosystem effects GitHub cannot immediately match.
3. **Vertical specialization with regulatory moats** - Fintech, healthcare, aerospace - where trust infrastructure and compliance tracking are inseparable from code speed. Generic commodity tools cannot serve these.

Without one of these, Cursor's business model experiences pricing pressure from Jevons Paradox. Demand increases (more teams needing AI coding assistance), but Cursor's ability to charge $20/month per seat deteriorates as free alternatives (Copilot, DIY) approach feature parity. This is not a demand problem; it is a value-capture problem.

**Strategic implication for investment:** Cursor's 1-3 year defensibility depends entirely on building irreplaceable moats before the Code Cost Curve compresses feature parity to zero margin. The window is 12-18 months. If moats are in place by Q4 2026 (proprietary data infrastructure and platform APIs), the company is defensible at est $1-2B valuation. If not, Cursor becomes an acquisition target for Microsoft/GitHub at est $200-400M (acqui-hire + feature-add premium). The difference in outcome is binary: platform moat or commodity feature.

**Sources**

- O'Neill, S. "When Code Gets Cheap, What Comes After SaaS?": https://www.linkedin.com/pulse/when-code-gets-cheap-what-comes-after-saas-sean-o-neill-kfsve/ - Code Cost Curve, Value Stack, moat analysis
- Jevons Paradox: https://en.wikipedia.org/wiki/Jevons_paradox - Economic principle of efficiency-driven consumption increase
- Prior module: Competitive Landscape - Feature parity timeline, DIY build costs, competitive threats
- Prior module: Market Sizing & TAM - Market size under different moat scenarios, TAM compression risk
The value stack maps where economic value is created and captured across the technology ecosystem serving Cursor's ICP: engineering teams at software-first companies, their toolchain vendors, the AI model providers powering those tools, and the cloud infrastructure underneath.

**Value Stack Position**

| Value Stack Layer | Cursor's Role | Current Value Capture | 24-Month Outlook |
|---|---|---|---|
| Engineering Teams (End Customer) | Buyer; pays est $20–$500K/yr per team; receives faster cycle time and output lift | Value received: 20–40% PR cycle time reduction; pays seat subscription | Winner: software demand grows; tool cost per output unit falls |
| DIY / Internal DevEx Builds | Substitute threat; teams building custom AI tooling on raw model APIs | $0 external capture; pure cost center | Pressure: Code Cost Curve lowers DIY barrier; Cursor's UX depth is the counterweight |
| VCS / Codebase Platform | Dependent and threatened; GitHub distributes Copilot while Cursor depends on GitHub for version control integration | GitHub: est $2B+ run-rate; GitLab: est $700M ARR (FY2025 public filing) | Holds: VCS lock-in unassailable; Copilot distribution is Cursor's primary structural risk |
| Cursor (AI-Native Focused App) | Core product position today; aspiring to System of Context | est $200M+ ARR mid-2025; $9B valuation | Conditional hold: survives if context moat established within 18 months |
| Commodity AI Coding Layer | Displaced by; primary competitive threat on price | Copilot: est $1B+ run-rate, compressing toward free tier | Loser: autocomplete commoditizes; inline features approach zero marginal cost |
| Foundation Models | Supplier and competitor; inference dependency is load-bearing risk | Anthropic: est $1B+ ARR; OpenAI: est $4B+ ARR | Winner: captures inference surplus; Anthropic's Claude Code directly threatens Cursor's agentic differentiation |
| Cloud Infrastructure | Infrastructure dependency | AWS: $100B+ annual revenue | Winner: AI compute demand scales regardless of which application layer wins |

**Cursor's layer position:** Cursor is a Focused Application play attempting to graduate to System of Context. The distinction is existential: Focused Applications face commoditization pressure as inference quality converges across providers; a System of Context - persistent, indexed codebase intelligence with team-level memory - carries genuine switching costs and pricing power. Cursor has not yet crossed that line.

**Code Cost Curve Impact**

The Code Cost Curve is the observed trend of the cost to produce equivalent code output halving approximately every 12 months, driven by GenAI coding tools. ([When Code Gets Cheap: What Comes After SaaS?](https://www.linkedin.com/pulse/when-code-gets-cheap-what-comes-after-saas-sean-o-neill-kfsve/))

**What gets cheaper:** Inline autocomplete and single-file suggestion quality are converging across providers. Raw Anthropic or OpenAI API calls already perform point coding tasks without a purpose-built editor. Basic refactoring assistance heads toward Copilot's free tier pricing by end of 2026.

**What gets more valuable:** Persistent codebase indexing that accumulates institutional knowledge across sessions. Reliable multi-file autonomous refactoring (Composer/Agent) requiring deep context rather than point inference. Enterprise audit trails, SSO, and workflow integration (MCP, CI/CD, ticketing) that embed Cursor in organizational processes rather than individual keystrokes.

**Timeline pressure:** At 12 months, autocomplete is effectively free (Copilot free tier, Amazon Q free tier). At 18–24 months, single-session generation is commoditized by raw model APIs. Cursor must establish its codebase context layer as a defensible System of Context within 18 months, or risk being perceived as a premium autocomplete tool with no sustainable pricing floor.

**Winners and Losers (1–3 Year Horizon)**

**Winners:** Foundation model providers (Anthropic, OpenAI, Google): inference demand scales regardless of which editor wins. Cloud infrastructure (AWS, Azure, GCP). GitHub/Microsoft: VCS moat plus Copilot distribution. Cursor: conditional on 18-month context layer execution.

**Losers:** Commodity AI coding plugins: pricing collapses toward zero or gets bundled by Microsoft. Traditional IDE vendors without AI-native differentiation. Junior and mid-level developers: AI now handles the rote coding tasks that formed the entry pathway for early-career engineers; near-term wage and hiring compression are real. Jevons Paradox dynamics may expand total software demand over a 5-year horizon, but the 1–3 year window is displacement-first.

**Cursor's position:** Conditional winner with a narrowing execution window. Tab and Composer outperform Copilot on product quality today. The gap is enterprise infrastructure (SOC 2 Type II, SSO) and a public API - both buildable, neither delivered.

**Jevons Paradox Assessment**

The Jevons Paradox is an economic principle stating that as technological progress increases the efficiency of resource use, total consumption of that resource tends to increase rather than decrease. ([Jevons paradox - Wikipedia](https://en.wikipedia.org/wiki/Jevons_paradox))

As code gets cheaper, total software demand expands: more products get built, more codebases require maintenance, more teams adopt AI assistance. Total market grows. The question is who captures the surplus.

Cursor today sits closer to commodity pressure than surplus capture. Autocomplete features are replicable; the intelligence surplus flows primarily to Anthropic and OpenAI, who supply the inference Cursor resells at uncertain margin.

Cursor can shift toward surplus capture by becoming the layer that makes every AI model reliably more useful on a specific team's codebase. If Cursor's indexed context transforms a generic Claude API call into an organization-aware, history-complete action, then demand expansion flows through Cursor rather than around it. That is the surplus-capture version of this business: Cursor as the persistent intelligence substrate, model-agnostic, embedded in organizational workflow, and compounding in value with every team session.

What it takes to shift: persistent indexed codebase context with team-level memory, a public API allowing agentic builders to consume Cursor's context rather than bypass it entirely, and enterprise workflow integration creating organizational switching costs. Each is buildable. None fully exists today.

**Sources**

*Frameworks and Methodology*
- [When Code Gets Cheap: What Comes After SaaS? (Sean O'Neill)](https://www.linkedin.com/pulse/when-code-gets-cheap-what-comes-after-saas-sean-o-neill-kfsve/) - Code Cost Curve definition and layer-by-layer breakdown; surplus capture vs. commodity pressure framing applied in Parts B and D
- [Jevons paradox - Wikipedia](https://en.wikipedia.org/wiki/Jevons_paradox) - Economic definition and spectrum framing for Part D

*Market and Company Data*
- [Stack Overflow Developer Survey 2024](https://survey.stackoverflow.co/2024/) - Developer tool adoption patterns; VS Code market share context
- [GitLab FY2025 Investor Relations](https://ir.gitlab.com) - GitLab ARR reference; public filing
- Cursor ARR (est $200M+ mid-2025) and valuation ($9B Series B 2025) - public reporting cited in prior modules; Cursor does not file public financials
- GitHub Copilot and Anthropic revenue estimates - derived from public analyst reporting; neither company discloses these figures separately; treat as informed estimates
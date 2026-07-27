The Value Stack represents a layered view of where value is created and captured across the technology ecosystem serving Cursor's ICP—from foundational infrastructure through end-customer deployment and value realization.

**Current Value Stack: Digital / Developer Tooling Ecosystem**

| Layer | Current Players | Annual Spend / Revenue Captured | Cursor's Role | 24-Month Outlook |
|---|---|---|---|---|
| End Customer (Enterprises / Teams) | Tech companies of all sizes | Receive productivity value; pay $0-300k/year for all AI-assisted coding tooling | Zero direct revenue from end customer today; target is $100-300k/year per mid-market team | Winner if team adoption sticks; Loser if Copilot bundling blocks team procurement |
| IDE / Developer Platform | VS Code (free, dominant), JetBrains (subscription model), Cursor | est $200-400M annually across all IDE tooling | **Cursor is focused application within IDE layer; positions as superior UX for agentic workflows** | Pressure: Copilot integrates Claude in 12mo, feature parity erodes defensibility |
| AI-Assisted Coding Assistant | GitHub Copilot, Claude for VS Code, JetBrains AI, Amazon CodeWhisperer, Cursor | est $2-3B globally (embedded in IDE subscriptions + standalone tools) | Competes directly; differentiates on model switching and agentic UX | Commoditizes: incumbents integrate multi-model support within 18mo |
| Foundation Models | OpenAI (GPT-4), Anthropic (Claude), Google (Gemini), open-source alternatives | est $8-15B annually (model API provider revenue) | Uses as upstream commodity; customer value prop depends on model diversity | Winner: demand for model APIs increases as code production scales; pricing power stays or increases |
| Cloud Infrastructure | AWS, Azure, Google Cloud | est $200B+ annually (broad; includes all compute) | Baseline dependency; no differentiation | Flat: supporting increased AI workloads but no margin expansion for Cursor |

**Cursor's Current Position:** Focused Application (IDE+AI integration layer) that routes code generation to best-fit foundation models. Positioned *above* foundational infrastructure and *below* System of Record / enterprise architecture. Does not own end-customer relationship at procurement level; competes as feature within developer choice, not budgetary purchase.

**Revenue capture today:** Individual developers ($15-20/month), small teams ($18-25/developer/month). Does not yet capture enterprise value (Copilot is incumbent); generates no direct licensing or architectural switching costs.

---

**Code Cost Curve Impact (12-36 Month Horizon)**

The Code Cost Curve describes the trend of cost to produce equivalent code output halving approximately every 12 months. [When Code Gets Cheap: What Comes After SaaS?](https://www.linkedin.com/pulse/when-code-gets-cheap-what-comes-after-saas-sean-o-neill-kfsve/)

As this curve compresses:

**What Gets Cheaper for Cursor's Competitors and Prospects**

IDE+AI integration commoditizes. Copilot will integrate Claude API routing within 12 months; JetBrains will follow. Multi-model switching, once Cursor's core differentiation, becomes a standard feature, not defensible moat. Cost of adding Claude support to Copilot is low (API integration); switching cost for enterprises is zero (Copilot remains bundled). Basic code generation (boilerplate, CRUD, tests) approaches free or becomes part of agent workflows, not IDE workflows. DIY alternatives become viable for mid-market teams (custom IDE wrapping raw LLM APIs costs est $100-300k in engineering hours, orders of magnitude lower than pre-AI alternatives).

**What Gets MORE Valuable**

Codebase understanding and context indexing. As generic code generation commoditizes, ability to generate code *specific to an organization's codebase, architecture patterns, and constraints* becomes defensible. This requires proprietary data (vector embeddings of code, architectural indexing, team patterns) that cannot be cheaply replicated. Cursor's observability advantage—understanding which model excels at which task types within a specific codebase—is valuable *only if* this data is proprietary and difficult to replicate. Model routing intelligence (data-driven selection of Claude for reasoning-heavy refactoring, GPT-4 for speed-critical boilerplate, emerging models for cost) is valuable if Cursor builds observability infrastructure that competitors lack. Trust and audit infrastructure becomes valuable as agents handle code generation at scale; developers and enterprises will demand provenance, compliance, and auditability that pure LLM APIs cannot provide.

**Timeline Pressure**

**12 months:** Copilot ships Claude integration; feature parity achieved. Cursor's UX differentiation persists temporarily but erodes as Microsoft invests in parity. Pricing pressure emerges: teams see no reason to pay Cursor if Copilot offers equivalent capability at lower cost (bundled) or no cost (free tier).

**18-24 months:** Code generation commoditizes. Agents begin handling 25-40% of development tasks; IDE-centric workflows become secondary. Cursor's IDE positioning becomes liability: developers assign work to agents via chat or API, not via IDE. Competitors building API-first agentic platforms (agents calling Cursor APIs vs. raw LLM APIs) emerge. Cursor's defensibility depends on whether it exposes stable, committed API surface for agents to depend on; if Cursor remains IDE-only, agents will bypass it entirely.

**24-36 months:** Full agentic development becomes default; IDE-centric tools are viewed as legacy. Cursor's current value prop (better IDE+AI UX) is irrelevant if developers are not launching IDE workflows. Market bifurcates: agentic platforms (where agents orchestrate code generation) and human-interactive IDEs (where developers manually code for complex, architectural work). Cursor must be one or the other; straddling both fails.

---

**Winners and Losers (1-3 Year Horizon)**

**Winners**

Foundation Models (Claude, GPT-4): Increased demand as code production scales; pricing power likely to hold or increase (models remain differentiated, supply constrained). Agentic Development Platforms: If Cursor pivots successfully, or if Anthropic, OpenAI, or new entrants build agentic platforms first. Codebase Intelligence Providers: Companies that own proprietary indexing, architectural understanding, or compliance intelligence.

**Losers**

Junior and mid-level developers: 10-15% employment pressure within 24-36 months as agents handle routine feature development, refactoring, and testing. Single-model-dependent tools: If one model (likely Claude or GPT-4) dominates for cost or capability, tools built on diversity (Cursor's positioning) lose differentiation argument. Cursor, if it remains IDE-only: Agents will call raw APIs or platform APIs, not launch IDE. IDE-as-primary-surface becomes secondary for code generation; Cursor becomes feature, not platform.

Cursor's current position: Winner (today). At inflection (12-18 months). Loser if IDE-only by 24 months.

---

**Jevons Paradox: Surplus Capture vs. Commodity Pressure**

The Jevons Paradox states that as a technology becomes more efficient (code production cheaper), total consumption of that resource increases rather than decreases. [Jevons Paradox](https://en.wikipedia.org/wiki/Jevons_paradox)

Cursor's current position sits on the "surplus capture" side of the spectrum: teams see value in vendor flexibility and multi-model optionality; Cursor captures premium pricing ($20/month vs. Copilot's $20/month) based on perceived differentiation, not cost. This is defensible *only if* Cursor owns something competitors cannot cheaply replicate.

Risk: Commodity pressure. If Copilot matches multi-model routing within 12 months and offers it at parity or lower cost (bundled into Office/GitHub contracts), Cursor shifts to commodity pressure economics: demand for AI-coding tools increases (more code shipped faster), but Cursor's pricing power and market share collapse because differentiation is gone.

To shift from commodity pressure toward surplus capture, Cursor must own:

1. **Agentic orchestration layer** that agents depend on for model selection, codebase context, and task routing. Agents calling Cursor APIs (not raw LLM APIs) creates switching cost.

2. **Observability and intelligence** that competitors cannot replicate: data-driven insights on which model excels at which task types within specific codebases, translated into cost optimization that delivers measurable ROI.

3. **Ecosystem lock-in**: developer tooling, agent partnerships, and integrations that create dependency on Cursor platform, not feature replacement.

Without these, Cursor is commodity-bound: increased demand for code generation tools, but Cursor's share and pricing decline as market commoditizes.

---

**Sources**

- When Code Gets Cheap, What Comes After SaaS: https://www.linkedin.com/pulse/when-code-gets-cheap-what-comes-after-saas-sean-o-neill-kfsve/
- Jevons Paradox: https://en.wikipedia.org/wiki/Jevons_paradox
- Build vs Buy: https://www.linkedin.com/pulse/build-vs-buy-make-beer-taste-better-sean-o-neill/
- GitHub Copilot roadmap signals and market adoption data: GitHub Octoverse 2024, GitHub Impact Report 2024
- Developer tool market research: Stack Overflow Developer Survey 2024, SlashData DevTools Report 2024
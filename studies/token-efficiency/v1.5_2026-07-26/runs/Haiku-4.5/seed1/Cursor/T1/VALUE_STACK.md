The value stack represents a layered view of where value is created and captured in the technology ecosystem serving Cursor's ICP—from end customer (engineering teams) down through IDEs, platforms, and foundation models, with each layer capturing a portion of developer willingness-to-pay.

| Value Stack Layer | Cursor's Role | Current Value Capture | 24-Month Outlook |
|---|---|---|---|
| **End Customer** (engineering teams, startups, enterprises) | Buyer | $0-20/mo individual; $50k+/yr team spending | **Holds.** Demand for faster shipping remains; pricing pressure intensifies |
| **Focused Applications** (Cursor, Copilot, Replit, Tabnine) | Direct competitor | Cursor est $10-20/mo individual; Copilot est $15M-30M ARR (1M+ users) | **Loser.** Feature parity collapses; bundling/distribution wins; margins compress |
| **Horizontal Platforms** (GitHub, VS Code, JetBrains) | Dependency / partial channel | GitHub est $3-5B platform revenue; VS Code distribution ~free | **Winner.** Platforms embed agents natively; Cursor becomes plugin competitor |
| **Foundation Models** (OpenAI, Anthropic, Google) | Dependency / cost layer | OpenAI est $1B+ 2024 revenue (all products); Anthropic est $500M+ ARR | **Winner.** Code gets cheaper; demand increases; API pricing becomes more competitive |
| **Cloud Infrastructure** (AWS, GCP, Azure) | Underlying | Azure est $60B+ annually (all cloud); inference cost declining | **Holds.** Beneficiary of scale; commoditized |

Cursor sits in the "Focused Applications" layer—squeezed between Platforms (who can embed features faster) and Foundation Models (whose cost curves erode pricing power). Copilot occupies the same layer but has distribution advantage (bundled into GitHub and Microsoft ecosystem). Cursor's value capture is precarious: it depends on developers preferring its native IDE experience and team analytics over Copilot's convenience and bundling. That preference has a shelf life.

**Code Cost Curve Impact on This Proposition**

The Code Cost Curve - the observed trend of the cost to produce equivalent code output halving approximately every 12 months, driven by GenAI coding tools - directly compresses value across Cursor's entire value stack. See [When Code Gets Cheap: What Comes After SaaS?](https://www.linkedin.com/pulse/when-code-gets-cheap-what-comes-after-saas-sean-o-neill-kfsve/) for full layer-by-layer breakdown.

As the cost curve compresses, **what gets cheaper for Cursor's prospects and competitors:**

- Routine coding tasks (boilerplate, testing, documentation, refactoring) become trivial to replicate with any LLM-backed IDE
- IDE feature parity: Copilot's reasoning gaps today (multi-file context, codebase understanding) close within 12 months as foundation models improve and Microsoft ships native agent orchestration
- Switching cost: every competitor can implement "Cursor's features" if feature differentiation is what Cursor sells

**What gets MORE valuable:**

- Orchestration and control: developers will demand APIs to compose agents (Cursor's agent orchestration roadmap is correct, but late)
- Team productivity measurement: as individual coding speed commoditizes, proving team-level ROI becomes the differentiator
- Codebase reasoning on large monorepos (500k+ LOC): proprietary codebase indexing and context windows remain defensible if Cursor owns this layer
- Trust and compliance: as agents handle more critical work, audit trails, determinism, and security become competitive advantages

**Timeline pressure:** By month 12, Copilot's multi-file reasoning closes to feature parity. By month 18-24, Microsoft embeds agent orchestration natively into VS Code and GitHub. At that point, Cursor's "native IDE" advantage is no longer unique—it's table stakes. Pricing power erodes to parity or bundling advantage. If Cursor has not established lock-in via agent APIs and team measurement by then, defensibility collapses.

**Winners and Losers (1-3 Year Horizon)**

**Winners:**
- Foundation model providers (OAI, Anthropic, Google): code gets cheaper but APIs become more essential; volume demand rises
- Platforms with native embedding (GitHub, Microsoft, VS Code ecosystem): distribution and bundling overcome feature differentiation
- Agent orchestration platforms that developers trust and adopt into team workflows
- Companies focused on team productivity measurement and compliance infrastructure

**Losers:**
- Standalone coding IDEs competing on feature parity (Cursor if it remains a "Copilot alternative")
- Professional services firms whose revenue is time-based coding work (agents reduce billable hours)
- Junior developers whose value proposition is "write boilerplate" (agents do this work faster and cheaper)

Cursor sits on the edge. Today it competes in the commodity-pressure zone (coding speed is commoditizing). To survive, it must shift to the surplus-capture zone by establishing ownership of the orchestration and measurement layers that become MORE valuable as code gets cheaper. That shift is feasible but depends on execution speed—within 18 months, before incumbents embed agents natively.

**Jevons Paradox Assessment**

The Jevons Paradox states that as technological progress increases resource efficiency, total consumption of that resource tends to increase rather than decrease. For Cursor, the resource is developer productivity. As code gets cheaper to produce, total software complexity, feature velocity, and volume of shipping increases—so total demand for development tools may grow. The question is not whether the market grows, but whether Cursor captures the surplus or whether it flows to incumbents and infrastructure layers.

Cursor operates on a spectrum between two outcomes:

**Surplus capture**: Cursor owns the orchestration layer that developers trust. As demand for faster shipping increases, willingness-to-pay for reliable agent orchestration increases. Pricing power is sustained at $50k-150k+ per team.

**Commodity pressure**: Cursor is perceived as a "Copilot alternative." As code gets cheaper, feature parity improves, bundling advantage dominates, and Cursor becomes a niche or acquired product. Pricing collapses to free or $5-10/mo.

Cursor is currently drifting toward commodity pressure. To shift toward surplus capture, it must:

1. Ship agent orchestration APIs and prove developers depend on them (by month 12-15)
2. Establish team measurement as a load-bearing purchase driver (by month 18)
3. Build proprietary moats in codebase reasoning or compliance (by month 24)

If Cursor executes on these, Jevons Paradox favors it—cheaper code drives demand for trustworthy orchestration. If Cursor delays, Jevons Paradox favors incumbents—cheaper code and feature parity make Cursor commoditized before it captures value.

The critical window is 18 months. After that, Microsoft's native embedding makes feature differentiation irrelevant and shifts the competitive game to distribution and bundling.

---

**Sources**
- [When Code Gets Cheap: What Comes After SaaS?](https://www.linkedin.com/pulse/when-code-gets-cheap-what-comes-after-saas-sean-o-neill-kfsve/) - Code Cost Curve framework and value stack layer analysis
- [Jevons Paradox](https://en.wikipedia.org/wiki/Jevons_paradox) - Economic principle on resource consumption and efficiency
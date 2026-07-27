The Value Stack maps where value is created and captured across the technology ecosystem serving Cursor's ICP, from cloud infrastructure up to the enterprise buying software, and shows which layers keep pricing power as code costs collapse.

**Current value chain (today, before AI-native coding environments are fully at scale)**

| Player Category | Who (examples) | Value Captured Today | Ecosystem Role |
|---|---|---|---|
| End Customer (enterprise eng org) | Stripe, Shopify, mid-market SaaS | Pays est $250–400/dev/yr for tooling; receives faster shipping, higher output/engineer | Buyer; funds the entire stack |
| Internal IT / DIY builds | In-house platform teams | Salaries, not license revenue | Builds homegrown wrappers; mostly buys editors |
| AI coding tools (Focused Apps) | Cursor, Copilot, Windsurf, Replit | est $5–7B category 2025 | Workflow/editing surface |
| Horizontal Platforms | GitHub, GitLab, JetBrains | est $2B+ (GitHub est $2B ARR) | Distribution, repo, CI hosting |
| Foundation Models | Anthropic, OpenAI | est $10B+ combined revenue, rising | Raw code-generation capability |
| Cloud Infrastructure | AWS, Azure, GCP | est $250B+ combined | Compute for inference and hosting |

End Customer value capture is non-zero and decisive: enterprises pay per-seat and receive measurable velocity (illustrative est 20% more merged PRs per the Customer Quotes module). They transact because output-per-engineer gains exceed seat cost.

**Cursor's position overlay:** Cursor sits in the Focused Application (AI-native startup) layer today, not yet System of Record. It serves individual developers and digital-native enterprise teams, displaces Copilot's autocomplete-first experience and browser-tab chat workarounds, and creates a new value layer: the edit-accept data flywheel and proprietary apply/retrieval models. Its ambition (per the Positioning module) is to climb into the System of Record / System of Context layer, owning the workflow and governance fabric above the interchangeable models.

| Value Stack Layer | Cursor's Role | Current Value Capture | 24-Month Outlook |
|---|---|---|---|
| End Customer (enterprise) | Buyer Cursor serves | est $250–400/dev/yr, rising to $100K–1M+ ACV | Holds; budget expands |
| Internal IT / DIY | Competitor (fork VS Code) | Low; most buy | Holds (low threat) |
| Focused Application | Cursor's home today | est $500M–1B+ ARR | Loser-trending if editor-bound; commoditizes |
| System of Record / Context | Cursor's target layer | Near-zero today | Winner IF governance + data flywheel ship |
| Foundation Models | Cursor's supplier/rival | Controls Cursor's COGS | Winner; captures surplus |
| Cloud Infrastructure | Underlying compute | Indirect | Winner; essential, hard to substitute |

**Part B - Code Cost Curve impact**

The Code Cost Curve is the observed trend of the cost to produce equivalent code output halving roughly every 12 months, driven by GenAI coding tools ([When Code Gets Cheap: What Comes After SaaS?](https://www.linkedin.com/pulse/when-code-gets-cheap-what-comes-after-saas-sean-o-neill-kfsve/)).

**1. What gets cheaper:** The editor chat/UX layer, model orchestration, retrieval plumbing, and "fork VS Code and wire an API" replication all get cheaper to build. As frontier models improve, raw code generation and single-file autocomplete commoditize toward zero differentiation. The features Cursor markets today are increasingly table stakes a funded team can approximate in months.

**2. What gets MORE valuable:** The proprietary edit-accept data flywheel and per-customer apply/retrieval models (data no model provider can see); enterprise governance, RBAC, audit, and SOC 2 trust infrastructure; institutional memory of how a specific company builds (switching cost); and headless execution spanning editor plus CI. These are the layers that resist commoditization because they depend on proprietary data and trust, not code volume.

**3. Timeline pressure:** Material weakening hits at roughly 12–24 months if no additional moats ship. Pricing/margin pressure is the near clock (within 12 months): as model providers ship comparable agents and inference dominates COGS, Cursor's resale spread compresses. By 24 months, an editor-only, model-dependent Cursor risks relegation to a human-in-the-loop niche while headless agentic budget accrues to Claude Code/Codex CLI. Must be in place by then: governance depth (per Gap Analysis, the critical-path first move), a credible headless API, and proprietary apply models that lower COGS and deepen switching cost.

**Part C - Winners and Losers (1-3 year horizon)**

**Winners:** Foundation model providers (Anthropic, OpenAI) capture surplus as demand for generated code explodes and they control the cost base, plus their own agents (Claude Code, Codex) ride the same models. Cloud infrastructure providers win on essential, hard-to-substitute compute. System-of-record/control-plane owners that hold proprietary data and governance win pricing power. Within Cursor's set, players who own a proprietary data-and-workflow layer above the models win.

**Losers:** Editor-bound tools that only resell inference and differentiate on UX (Cursor's current exposure, and Windsurf, JetBrains AI, generic autocomplete) face eroding pricing power as their differentiation commoditizes. The directly impacted labor pool, junior and mid-level software engineers, faces near-term pressure on hiring levels and wage growth as output-per-engineer rises and teams ship more with fewer hands (per the Startup Founder JTBD: "eight engineers vs a roadmap for twenty"). Jevons dynamics may expand total software demand and eventually reabsorb some of this labor, but near-term displacement of incremental hiring is real and should be acknowledged honestly.

**Where Cursor sits:** On the spectrum, Cursor sits in the contested middle today, a Focused Application with a genuine but eroding data-flywheel edge, leaning toward the losing side if it stays editor-bound and model-dependent. To reach the winning side it must convert the edit-accept flywheel into proprietary apply models, ship governance to lock enterprise NRR, and own headless execution before the providers close the window.

**Part D - Jevons Paradox**

The Jevons Paradox states that as technological progress increases the efficiency of resource use, total consumption of that resource tends to increase rather than decrease ([Jevons paradox](https://en.wikipedia.org/wiki/Jevons_paradox)). As code gets dramatically cheaper to produce, total volume of software written will rise sharply: more applications, more experiments, more code per team. Demand for coding assistance grows. The question is who captures that surplus.

On the spectrum from surplus capture (demand rises and pricing power holds because the product is essential and hard to substitute) to commodity pressure (demand rises but pricing power collapses because the product is interchangeable), Cursor sits closer to commodity pressure today. Its editing surface is increasingly substitutable, and it resells a cost base it does not control, so rising code volume can flow as margin to the model providers and cloud, not to Cursor. The interchangeability is the problem: if a buyer can swap Cursor for Copilot or a CLI agent with limited loss, volume growth does not convert to pricing power.

To shift toward surplus capture, Cursor must make itself hard to substitute: per-customer apply/retrieval models trained on edit-accept data that a generic provider cannot replicate (so leaving means abandoning a model trained on your codebase), governance and audit infrastructure enterprises cannot easily rip out, and ownership of the workflow that spans editor and headless execution. If those hold, rising code volume drives expanding, defensible seat-plus-usage revenue. If they do not, Cursor rides demand growth with collapsing pricing power, the commodity-pressure outcome.

Sources:
- [When Code Gets Cheap: What Comes After SaaS?](https://www.linkedin.com/pulse/when-code-gets-cheap-what-comes-after-saas-sean-o-neill-kfsve/) - Code Cost Curve, Value Stack layer-by-layer, and surplus-vs-commodity capture framing.
- [Jevons paradox](https://en.wikipedia.org/wiki/Jevons_paradox) - definition and surplus-capture spectrum.
- [Helmer's 7 Powers](https://7powers.com) - cornered-resource and switching-cost lens for the proprietary data flywheel.
- [GitHub Octoverse](https://octoverse.github.com) - developer population and platform-layer scale.
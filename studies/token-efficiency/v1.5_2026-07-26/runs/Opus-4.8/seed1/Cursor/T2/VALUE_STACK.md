**Part A - Value Stack Position**

The Value Stack is a layered view of where value is created and captured in the technology ecosystem serving Cursor's ICP (engineering orgs of 50–2,000 developers), from the cloud and models underneath to the enterprise buyer on top.

**Today's value chain (pre-scale):** The end customer is the engineering org, which pays est $20–40/seat/month plus rising agent-task usage and receives higher shipped-work per engineer. Above raw infrastructure (AWS/Azure/GCP, est $100B+ cloud spend) sit foundation models (Anthropic, OpenAI, Google), capturing the surplus and the pricing power because their output is essential and hard to substitute. Cursor sits in the application layer, converting model output into a governed authoring workflow. Incumbent distribution (GitHub/Microsoft) and enterprise code-context (Sourcegraph) flank it. Cursor's projected move: climb from focused application toward a governance and orchestration layer (a system-of-context) that every model and agent routes through, displacing first-party CLIs and the Copilot default while creating a new "agent-task" spend layer.

| Value Stack Layer | Cursor's Role | Current Value Capture | 24-Month Outlook |
|---|---|---|---|
| End customer (eng org) | Buyer | Pays est $20–40/seat/mo + usage | Holds: demand rises as code cheapens |
| Cloud infrastructure | None (consumes) | est $100B+ pool, AWS/Azure/GCP | Winner: volume up |
| Foundation models | Supplier + rival | High; Anthropic/OpenAI/Google own pricing | Winner: surplus capture |
| Horizontal platforms / first-party CLIs | Emerging rival | Claude Code, Codex, Gemini CLI undercut stack margin | Winner at Cursor's expense |
| Focused application (AI-native IDE) | Cursor today | est $500M–$1B run-rate | Loser if static: editor is replicable |
| System-of-context / governance | Cursor's target | Near-zero today | Winner if built: durable layer |
| Commodity app SaaS / Copilot default | Incumbent | Bundled into GitHub Enterprise | Holds via distribution, not quality |

**Where Cursor sits today:** a Focused Application (best-in-class AI-native editor) attempting to become a System of Context and governance control plane. It is not yet Vertical SaaS with Real Moats, because the editor is a VS Code fork on rented models. The moat thesis lives entirely in the governance and agent-task orchestration layer it has not yet built.

**Part B - Cost Curve Impact**

The Code Cost Curve is the observed trend of the cost to produce equivalent code output halving roughly every 12 months, driven by GenAI coding tools ([When Code Gets Cheap: What Comes After SaaS?](https://www.linkedin.com/pulse/when-code-gets-cheap-what-comes-after-saas-sean-o-neill-kfsve/)).

**1. What gets cheaper (easier to replicate):** the editor shell and autocomplete (a fork others can clone), multi-model routing (commoditizing as providers standardize APIs), and basic agent loops. These are code, and code is the thing collapsing in price. A capable Cursor-like editor is increasingly a weekend, not a moat.

**2. What gets more valuable:** proprietary code-context and memory accumulated across a customer's repos; contractual trust infrastructure (no-train guarantees, audit logs, SSO/SCIM) that Security will approve; model neutrality as data sovereignty (suppliers structurally cannot offer it); and a stable agent-task runtime that becomes the system-of-record for how work is allocated. Scarcity moves up the stack toward governance, trust, and switching cost, away from the authoring surface.

**3. Timeline pressure:** pricing pressure is already here; first-party CLIs undercut Cursor's stack margin within 12 months. The editor's differentiation materially weakens by 24 months if governance (the L-effort table-stakes bundle from Gap Analysis) and a credible agent surface are not shipped. By 36 months, without proprietary code-context lock-in, Cursor risks being a thin, margin-compressed reseller of others' models. Must be in place by month 12–18: enterprise admin, no-train/SOC 2, usage analytics, enforced multi-model routing.

**Part C - Winners and Losers (1-3 year horizon)**

**Winners:** foundation-model owners (essential input, pricing power, and now first-party tooling); cloud infrastructure (volume rises); and whoever owns the governance/orchestration and trust layer that agents must route through. Microsoft holds via distribution even without a quality lead.

**Losers:** pure editor/autocomplete plays with no governance (compressed from below); single-provider CLI tools as buyers demand neutrality; and, critically, the affected labor pool. As code output cheapens, near-term pressure falls on junior developers and contract engineering hours: fewer roles per unit of output, wage and hiring pressure inside Cursor's own ICP over 1-3 years. Jevons dynamics may expand total software demand later, but near-term displacement of entry-level coding labor is real.

**Cursor today** sits in the middle, a loved Focused Application drifting toward "loser" economics unless it converts developer love into the governance and agent-task moat. The required change: own proprietary code-context, audit, and orchestration before month 18.

**Part D - Jevons Paradox Assessment**

The Jevons Paradox holds that as efficiency in using a resource rises, total consumption of that resource increases rather than falls ([Jevons paradox](https://en.wikipedia.org/wiki/Jevons_paradox)). Here the resource is code: cheaper code means orgs build far more software, so demand for AI coding tooling grows, not shrinks.

On the spectrum from surplus capture (demand rises and pricing power holds because the product is essential and hard to substitute) to commodity pressure (demand rises but pricing collapses because the product is interchangeable), Cursor sits today near the commodity-pressure end. Its editor is substitutable, and the essential, hard-to-substitute input (the model) belongs to its suppliers, who capture the surplus. Rising demand alone does not protect Cursor; it could process far more agent-tasks at ever-thinner margin.

**To shift toward surplus capture,** Cursor must make itself the part agents cannot route around: the governed system-of-record holding proprietary cross-repo context, audit trails, and enforced neutrality that buyers depend on and suppliers structurally cannot replicate. That converts interchangeable authoring into an essential control layer, the only path from "more volume, less margin" to "more volume, held pricing."

**Sources**
- [When Code Gets Cheap: What Comes After SaaS? (Sean O'Neill)](https://www.linkedin.com/pulse/when-code-gets-cheap-what-comes-after-saas-sean-o-neill-kfsve/) - Value Stack and Code Cost Curve framework, moat-erosion-when-code-is-cheap.
- [Jevons paradox (Wikipedia)](https://en.wikipedia.org/wiki/Jevons_paradox) - surplus-capture vs commodity-pressure spectrum.
- [7 Powers](https://7powers.com) - durability of leads versus moats.
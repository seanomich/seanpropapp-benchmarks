**Part A — Value Stack Position**

The Value Stack is a layered view of where value is created and captured in the technology ecosystem serving Cursor's ICP (engineering teams at scaling and regulated software companies), from cloud silicon at the base to the enterprise buying the software at the top.

Today's chain, before AI-native authoring is fully at scale: enterprises (the End Customer) pay est $25–30 per developer per month and receive faster shipping and lower cost-per-feature; internal IT/DIY harnesses assemble free CLIs and open-source (Aider) at labor cost; horizontal platforms (GitHub/Microsoft) bundle Copilot into existing EAs; foundation model providers (Anthropic, OpenAI, Google) capture the largest and fastest-growing slice via inference; cloud infrastructure (AWS, Azure, GCP) underpins all of it. Cursor today sits as a focused application layered on top of frontier APIs, displacing the standalone editor and the casual Copilot extension, and creating a new "governed team workflow" layer above raw authoring.

| Value Stack Layer | Cursor's Role | Current Value Capture | 24-Month Outlook |
|---|---|---|---|
| End Customer (eng orgs) | Buyer of velocity + governance | est $11–14B AI-dev spend pool | Holds (spend rises) |
| Internal IT / DIY harness | Substitute (skilled buyers wire CLIs) | Labor cost only | Winner (cheaper to self-build) |
| Focused App (Cursor, Windsurf) | Cursor's home today | est $1B run-rate | Contested |
| Commodity App SaaS / extensions | Copilot-class authoring | Bundled, near-zero marginal | Loser (commoditizes) |
| Horizontal Platform (GitHub/MS) | Bundler, distribution | Massive, EA-attached | Winner (distribution) |
| Foundation Models | Cursor's supplier + rival | Largest, fastest-growing | Winner (surplus capture) |
| Cloud Infra | Base layer | Utility-scale | Holds |

Cursor is a **Focused Application play today, attempting to climb into a System-of-Record / control-plane position** (the governed workflow layer). It is not yet a real moat-bearing layer: the governance, on-prem, and owned-model assets that would make it one are roadmap, per Gap Analysis.

**Part B — Cost Curve Impact**

The Code Cost Curve is the observed trend of the cost to produce equivalent code output halving roughly every 12 months, driven by GenAI coding tools ([When Code Gets Cheap: What Comes After SaaS?](https://www.linkedin.com/pulse/when-code-gets-cheap-what-comes-after-saas-sean-o-neill-kfsve/)).

**What gets cheaper (easier to replicate):** the authoring loop itself, multi-file edits, codebase chat, tab/autocomplete, and basic agentic execution. As frontier models improve, the in-editor experience that is Cursor's proven strength (high senior-engineer DAU) becomes the table-stakes layer that providers ship natively in their CLIs and that a competent platform team can assemble from APIs in weeks. The forked-IDE UX advantage compresses fastest.

**What gets MORE valuable:** anything providers structurally cannot give an engineer who self-assembles. Specifically: on-prem/sovereign deployment (code never leaves the boundary), org-wide policy and audit trails, cross-team standardization, proprietary usage telemetry that trains owned models and reduces inference dependence, and signed security posture (SOC 2, DPAs). These are governance, trust, and data-flywheel assets, not code-generation assets.

**Timeline pressure:** pricing pressure is **now (0–12 months)** as Copilot bundling and provider CLIs undercut per-seat economics and squeeze gross margin on inference passthrough. The current "best AI editor" value proposition materially weakens at **18–24 months** if no additional moat ships. By then Cursor must have, at minimum: a hardened governance/audit tier and VPC isolation (achievable in v1), a credible on-prem/sovereign path certified (12–24 months), a programmable agent surface at CLI parity, and early owned-model substitution to defend margin. Miss these and Cursor reprices from infrastructure to commoditizing-app.

**Part C — Winners and Losers (1–3 Year Horizon)**

**Winners:** Foundation model providers (Anthropic, OpenAI, Google) capturing surplus as inference demand explodes; horizontal distributors (Microsoft/GitHub) leveraging bundled procurement; and any platform that owns the **governance, trust, and on-prem layer** that frontier code-gen being free does not erode. Internal DIY teams also win on cost where governance is not required.

**Losers:** Thin model-wrapper editors with no owned model and no governance moat (pricing collapses toward the cost of the underlying API). Subscale focused apps (Windsurf-class, post-Cognition instability) lacking both best-in-class UX and model ownership. And honestly, the impacted labor pool: as code-gen cheapens, near-term pressure falls on junior developer hours and headcount growth ("do more with same headcount" is already an explicit ICP trigger), even if Jevons dynamics expand total software demand later.

**Where Cursor sits:** straddling the line. Its proven editor value is on the losing (commoditizing) side; its unbuilt governance/on-prem/owned-model layer is on the winning side. To land on the winning side it must convert the workflow-and-trust layer from roadmap to shipped before the 18–24 month authoring-loop commoditization fully arrives.

**Part D — Jevons Paradox Assessment**

The Jevons Paradox holds that as efficiency of using a resource rises, total consumption of that resource increases rather than falls ([Jevons paradox](https://en.wikipedia.org/wiki/Jevons_paradox)). Here the resource is code generation: as it gets radically cheaper, total software built will expand sharply.

The question is who captures that surplus. At the surplus-capture end, a producer holds pricing power because its product is essential and hard to substitute. At the commodity-pressure end, demand rises but pricing collapses because the product is interchangeable. **Cursor today sits closer to the commodity-pressure end:** more code will be written, but the authoring tool is increasingly substitutable, and Cursor pays a provider for every premium call, so volume growth can flow straight through to its suppliers' margins rather than its own.

To shift toward surplus capture, Cursor must own something that remains scarce when code is free: the trusted, governed, sovereign-deployable workflow of record, plus owned models that convert telemetry into proprietary quality and break the per-call cost passthrough. That layer is essential (security teams must sign off), hard to substitute (providers structurally cannot offer on-prem governance over their own boundary), and compounding (telemetry flywheel). Build it and rising code volume becomes Cursor's surplus; fail to, and Cursor is an airline-style intermediary watching demand soar while margin leaks upstream to the model layer.

Sources
- [When Code Gets Cheap: What Comes After SaaS? (Sean O'Neill)](https://www.linkedin.com/pulse/when-code-gets-cheap-what-comes-after-saas-sean-o-neill-kfsve/) - Code Cost Curve and Value Stack framework, surplus-capture vs commodity-pressure logic.
- [Jevons paradox (Wikipedia)](https://en.wikipedia.org/wiki/Jevons_paradox) - definition applied to code-generation demand.
- [Build vs Buy (Sean O'Neill)](https://www.linkedin.com/pulse/build-vs-buy-make-beer-taste-better-sean-o-neill/) - DIY-harness substitution threat at the Internal IT layer.
**The Value Stack maps where value is created and captured across the technology ecosystem serving software engineering organizations, from the developers who write code down to the infrastructure and models underneath them.**

**Part A: Value Stack Position**

Before AI-native coding tools reached scale, value in this chain looked roughly like this: the End Customer (engineering orgs at companies like Stripe or Shopify) paid for productivity and shipped features, receiving faster releases and lower headcount pressure in return, an estimated $40-50B in annual global developer-tooling spend. GitHub/GitLab occupied the System of Record layer (est $1-2B and est $700M revenue respectively), owning where code lives and how it's reviewed. IDE vendors (Microsoft/VS Code, JetBrains) held the Focused Application/editor layer, largely monetized indirectly through platform lock-in rather than direct fees. Cloud Infrastructure (AWS, Azure, GCP) and Foundation Models (OpenAI, Anthropic, Google) sat underneath, capturing compute and inference spend. SIs and DIY internal tooling filled gaps analyst-grade software didn't reach.

Cursor's entry inserted a new layer between the IDE and the developer's daily workflow: an agentic editing surface that reasons across the full codebase rather than completing single lines. It displaces the "commodity autocomplete" portion of Copilot's value and competes for developer attention against Claude Code and Codex CLI, both owned by its own model suppliers. It does not yet displace System of Record (GitHub) or Cloud Infrastructure; it depends on both.

| Value Stack Layer | Cursor's Role | Current Value Capture | 24-Month Outlook |
|---|---|---|---|
| End Customer (engineering orgs) | Buyer; receives velocity, ramp-time reduction | Captures most surplus (time saved exceeds seat price) | Winner |
| System of Record (GitHub/GitLab) | Adjacent; Cursor reads/writes through it | est $2-3B combined | Holds |
| Focused Applications (Cursor, Windsurf) | Cursor's home layer today | est $500M-1B ARR range (estimate, unverified) | Holds/at risk |
| Commodity Application SaaS (autocomplete-only) | Layer Cursor is displacing | Shrinking | Loser |
| Horizontal Platforms (Microsoft 365/GitHub bundle) | Distribution competitor (Copilot) | est $10B+ bundled software revenue | Winner (distribution) |
| Foundation Models (Anthropic, OpenAI) | Supplier and direct competitor | est $10-15B combined revenue run-rate | Winner |
| Cloud Infrastructure (AWS, Azure) | Underlying compute | Large, stable | Winner |

Cursor sits as a **Focused Application**, not yet a System of Record and not a Vertical SaaS with structural moats. It is the layer most exposed to compression, since it owns neither the data of record (the repo) nor the model, only the editing experience stitched between them.

**Part B: Cost Curve Impact**

The Code Cost Curve describes the observed trend of the cost to produce equivalent code output halving approximately every 12 months, driven by GenAI coding tools ([When Code Gets Cheap, What Comes After SaaS?](https://www.linkedin.com/pulse/when-code-gets-cheap-what-comes-after-saas-sean-o-neill-kfsve/)).

**What gets cheaper:** the chat-wrapper and basic multi-file editing capabilities Cursor offers today become trivially replicable, per the Competitive Landscape's DIY assessment. Windsurf-class clones and internal forks already prove this; frontier-model API access is commoditizing the reasoning layer itself.

**What gets more valuable:** proprietary edit-data used to train the Tab completion model, accumulated codebase-indexing performance across millions of real repos, enterprise trust infrastructure (SSO, zero-retention, VPC), and the accumulated switching cost of a standardized workflow inside a 500+ engineer org. None of these compress at the same rate as raw generation capability.

**Timeline pressure:** at 12 months, pricing pressure is already visible (free-tier Claude Code, Codex CLI bundled into ChatGPT plans). At 24 months, if Cursor has not shipped a defensible enterprise trust layer and reduced single-supplier dependency, its core differentiation (editing UX layered on someone else's model) becomes indistinguishable from first-party alternatives sold at cost by the model vendors themselves. By then, proprietary data moats and enterprise certification must be in place, or Cursor risks being valued as a feature, not a platform, echoing the Gap Analysis conclusion.

**Part C: Winners and Losers**

**Winners:** Foundation model vendors (Anthropic, OpenAI), who capture value regardless of which wrapper wins; Microsoft/GitHub, via bundled distribution; engineering organizations broadly, who capture most of the productivity surplus as buyers.

**Losers:** thin wrapper/autocomplete vendors without proprietary data or enterprise trust layers; and, per the labor-displacement principle, the pool of junior/mid-level engineers whose boilerplate and refactor work is most directly substituted, facing near-term wage and hiring pressure over the next 1-3 years even if long-run demand for software expands.

**Cursor today** sits closer to the losing side of this spectrum than its valuation implies: it is a well-differentiated wrapper without an owned model or System of Record position. To shift sides, it needs the enterprise trust layer and proprietary data flywheel identified in Competitive Landscape and Gap Analysis.

**Part D: Jevons Paradox**

The Jevons Paradox holds that as technology increases the efficiency of resource use, total consumption of that resource tends to rise rather than fall ([Jevons paradox](https://en.wikipedia.org/wiki/Jevons_paradox)).

As coding gets cheaper, total demand for software should rise, more features, more internal tools, more experimentation. The question is whether Cursor captures that surplus or merely enables it. Today Cursor sits closer to the commodity-pressure end: its core capability (agentic editing on top of a third-party model) is substitutable by Claude Code, Codex CLI, or an internal build, so rising demand for AI-assisted coding does not guarantee rising pricing power for Cursor specifically, it may just as easily flow to the model vendors underneath it. Shifting toward surplus-capture requires owning something non-substitutable: a proprietary fine-tuned model trained on real edit outcomes, enterprise trust certification competitors can't quickly match, or deep standardization lock-in across a large engineering org, mirroring the "walk the value chain" discipline of finding where real cost-to-serve advantage lives, not just where usage is high.

**Sources**
- [When Code Gets Cheap, What Comes After SaaS?](https://www.linkedin.com/pulse/when-code-gets-cheap-what-comes-after-saas-sean-o-neill-kfsve/) - Value Stack and Code Cost Curve framework applied throughout.
- [Jevons paradox](https://en.wikipedia.org/wiki/Jevons_paradox) - definition applied in Part D.
- [Leaders must Walk the Value Chain](https://www.linkedin.com/pulse/leaders-must-walk-value-chain-sean-o-neill/) - informs the surplus-capture vs. commodity-pressure framing in Part D.
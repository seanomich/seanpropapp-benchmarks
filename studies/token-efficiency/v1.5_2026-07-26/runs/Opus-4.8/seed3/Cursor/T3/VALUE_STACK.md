The Value Stack is a layered view of where value is created and captured in the software-creation ecosystem serving Cursor's ICP, from the cloud and models at the bottom to the engineering teams and enterprises that buy at the top.

**Current value chain (pre-scale, today)**
- **End customer (the enterprise that builds software):** spends est $300–600 per developer per year on AI coding tools, inside an est $6–9B addressable enterprise budget pool. Receives faster cycle time, the value they actually transact for; this layer is non-zero and growing.
- **Internal IT / DIY builds:** wiring frontier APIs directly captures est 70–80% of raw generation value but never reproduces the loved flow.
- **Workflow / editor layer (Cursor, Copilot):** captures the subscription margin between raw model cost and willingness to pay.
- **Foundation models (Anthropic, OpenAI):** capture the intelligence rent Cursor pays as COGS; vertically integrating upward via Claude Code and Codex.
- **Cloud infrastructure (AWS, Azure, GCP):** captures compute spend beneath everyone.

**Part A — Value Stack Position**

| Value Stack Layer | Cursor's Role | Current Value Capture | 24-Month Outlook |
|---|---|---|---|
| End customer (eng orgs <2,000) | Buyer | est $300–600/dev/yr | Holds (demand rises) |
| Internal IT / DIY | Threat (substitute) | 70–80% of raw value | Winner (cheaper to DIY) |
| Focused Application (agentic editor) | Cursor today | Subscription margin | Pressured |
| System of Record (governed surface) | Cursor's target | Not yet captured | Winner if built |
| System of Context (edit-acceptance data) | Cursor's latent asset | Underexploited | Winner if owned |
| Foundation Models | Supplier + rival | Intelligence rent | Winner |
| Cloud Infrastructure | Supplier | Compute spend | Holds |

Today Cursor is a **Focused Application** play (a beloved AI-native editor) attempting to convert into a **System of Record + System of Context** play (the governed surface plus the proprietary edit-acceptance dataset). It is explicitly not Vertical SaaS with a real moat yet, because its core capability rents intelligence it does not own.

**Part B — Code Cost Curve Impact**

The Code Cost Curve is the observed trend of the cost to produce equivalent code output halving roughly every 12 months, driven by GenAI coding tools ([When Code Gets Cheap: What Comes After SaaS?](https://www.linkedin.com/pulse/when-code-gets-cheap-what-comes-after-saas-sean-o-neill-kfsve/)).

**1. What gets cheaper (commoditizing):** raw autocomplete, single- and multi-file edits, chat-over-codebase, and the editor shell itself. As models get cheaper and more capable, the generation quality that differentiates Cursor today narrows toward parity, and DIY API wiring captures most of it. The VS Code fork is not the moat.

**2. What gets more valuable:** the proprietary edit-acceptance telemetry (which suggestions humans actually keep, the only asset model owners cannot clone from outside), enterprise trust infrastructure (zero-retention, SSO/SCIM, SOC 2, sovereign deployment) that gates the est $6–9B pool, the board-defensible velocity audit trail, and a versioned agent/CLI surface that becomes embedded pipeline dependency. Value migrates from generation to governance, accountability, and data.

**3. Timeline pressure:** pricing pressure on the est $300–600/dev/yr is plausible inside **12 months**. The current value proposition becomes materially weaker by **24 months** if the three moats (owned/fine-tuned models on edit-acceptance data, enterprise/sovereign deployment, sticky agent/CLI surface) are not in place. Minimum that must ship first: the governed enterprise tier (deployment + audit + admin analytics) and a documented agent/CLI endpoint. Owned models are the longest, least-certain pole and must not gate v1.

**Part C — Winners and Losers (1–3 years)**

**Winners:** foundation-model owners (Anthropic, OpenAI) who capture intelligence rent and integrate upward; cloud infra (compute demand rises with Jevons effects); enterprises that own governance, proprietary data, and trust; DIY teams for commodity generation.

**Losers:** pure editor/autocomplete layers with no data or governance moat (this is where Copilot's bundled autocomplete and an unevolved Cursor both sit); the **junior and mid-level developer labor pool**, which faces real near-term pressure on hours, headcount growth, and wage leverage as generation commoditizes (Jevons may expand total software demand and reverse this longer term, but the 1–3 year displacement is genuine and should not be soft-pedaled).

**Where Cursor sits:** on the commodity-pressure side today, riding UX delight atop rented intelligence. To move to the winning side it must convert beloved usage into the compounding edit-acceptance dataset and the governed System of Record before the layer beneath it commoditizes.

**Part D — Jevons Paradox Assessment**

The Jevons Paradox holds that as a resource becomes more efficient to use, total consumption rises rather than falls ([Jevons paradox](https://en.wikipedia.org/wiki/Jevons_paradox)). As code gets cheap, the world will write far more software, not less, so total demand for coding tools expands sharply.

The question is who captures that surplus. At the **surplus-capture** end, demand rises and pricing power holds because the product is essential and hard to substitute. At the **commodity-pressure** end, demand rises but pricing collapses because the product is interchangeable.

Cursor sits closer to **commodity pressure today**: more code will be written, but the editor surface is substitutable and the intelligence is rented, so volume growth can coincide with per-seat price erosion. It moves toward **surplus capture** only by owning something non-substitutable: the edit-acceptance dataset that makes agents trustworthy, the governance and audit layer a VP Eng can defend to a board, and the embedded agent/CLI pipeline dependency that raises switching costs. Those convert rising volume into durable pricing power; without them, Cursor harvests volume at falling margin while model owners capture the surplus beneath it.

**Sources**
- [When Code Gets Cheap, What Comes After SaaS? (Sean O'Neill)](https://www.linkedin.com/pulse/when-code-gets-cheap-what-comes-after-saas-sean-o-neill-kfsve/) - Code Cost Curve, Value Stack, and moat-disruption framework used throughout Parts A–D.
- [Jevons paradox (Wikipedia)](https://en.wikipedia.org/wiki/Jevons_paradox) - definition and surplus-capture vs commodity-pressure spectrum in Part D.
- [Build vs Buy (Sean O'Neill)](https://www.linkedin.com/pulse/build-vs-buy-make-beer-taste-better-sean-o-neill/) - DIY 70–80% value-capture threat in Parts A and C.
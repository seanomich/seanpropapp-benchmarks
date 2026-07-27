The Value Stack is a layered view of where value is created and captured in the technology ecosystem serving Cursor's ICP: high-velocity software teams of 20–2,000 engineers, from the cloud and foundation-model substrate up through tooling to the enterprises that buy.

**Part A: Value Stack Position**

Current value chain (pre-scale), top to bottom. The end customer (enterprises buying dev tooling) spends est $30B+ annually on developer tools and pays for output: faster shipping, fewer engineers per unit of software. Internal IT / DIY assembles open-source agents (Aider, Cline) at near-zero license cost. Focused applications (Cursor, Windsurf) capture est $100M–500M ARR each as the AI-native editor layer. Horizontal platforms and foundation models (Anthropic, OpenAI) capture the inference spend that sits beneath Cursor, est tens of billions and rising. Cloud infrastructure (AWS, Azure, GCP) underpins all of it.

| Value Stack Layer | Cursor's Role | Current Value Capture | 24-Month Outlook |
|---|---|---|---|
| End Customer (eng orgs) | Buyer of velocity | Pays per seat + usage | Holds; demand rises |
| Internal IT / DIY (Aider, Cline) | Substitute below Cursor | Near-zero license | Winner on price; erodes Cursor floor |
| Focused Application (Cursor, Windsurf) | Cursor's home today | est $100M–500M ARR | Contested; thin moat |
| System of Record (AI-authorship ledger) | Cursor's aspiration | Near-zero today | Winner if Cursor builds it |
| Foundation Models (Anthropic, OpenAI) | Cursor's supplier + rival CLIs | est tens of $B | Winner; captures surplus |
| Cloud Infra (AWS, Azure, GCP) | Substrate | Largest pool | Holds |

Cursor today is a Focused Application play: an AI-native editor sitting above the model layer, monetizing the GUI surface. The investment thesis (per prior modules) is a deliberate move up-stack to a System of Record / System of Context play, the governed ledger of everything AI writes, where switching cost and CISO ownership create durable capture. That layer does not yet exist at scale.

**Part B: Cost Curve Impact**

The Code Cost Curve is the observed trend of the cost to produce equivalent code output halving roughly every 12 months, driven by GenAI coding tools ([When Code Gets Cheap: What Comes After SaaS?](https://www.linkedin.com/pulse/when-code-gets-cheap-what-comes-after-saas-sean-o-neill-kfsve/)).

What gets cheaper (and thus undefensible): in-flow autocomplete and multi-file edit, the core Cursor experience, becomes commodity as model providers embed the same capability natively in CLIs (Claude Code, Codex). The editor-as-thin-wrapper is the most exposed surface. A competent VS Code fork plus a frontier model API is now a weekend project; the GUI itself approaches zero marginal differentiation.

What gets more valuable: proprietary, non-code assets the model cannot regenerate. Specifically: (1) deep whole-codebase context and retrieval tuned across millions of lines; (2) the governed audit record of who prompted what, which model, where it landed, a compliance artifact CISOs own; (3) model-agnostic routing and telemetry that turn model proliferation into a procurement advantage; (4) cross-account benchmarks on productivity deltas that no single model vendor can assemble. These are data and trust moats, not code moats, so the cost curve strengthens them.

Timeline pressure: pricing pressure is live now (sub-12 months) as Copilot bundling and CLI token pricing anchor below Cursor's seat price. The material weakening point is 12–24 months: when model-provider CLIs reach editor-quality context and the Agentic persona migrates, Cursor's editor-bound value erodes unless the audit ledger, routing/governance, and API/agent surface are shipped and adopted. The governance ledger and admin model-controls must be in production and CISO-validated by month 18; the headless API surface by month 12 to prevent Agentic leakage.

**Part C: Winners and Losers (1-3 Year Horizon)**

Winners: foundation-model providers (Anthropic, OpenAI), who capture rising inference demand and own the layer Cursor depends on; Microsoft/GitHub, whose distribution converts cheap code into bundled seats at near-zero marginal cost; and any tool that owns the governance/audit/system-of-record layer agents cannot bypass. Cloud infrastructure holds.

Losers: thin editor wrappers and undifferentiated AI-native IDEs (Windsurf and Cursor's own editor surface if it stays GUI-bound) face margin compression as the wrapped capability commoditizes. The exposed labor pool is junior and mid-level engineers: as code-production cost halves, near-term pressure falls on hours, headcount growth, and wage leverage for routine coding roles (the Dana Whitfield "stopped backfilling two roles" quote is the buyer-side mirror of this). Jevons dynamics (cheaper software expanding total demand for engineers) may reverse this over 3+ years, but near-term displacement of routine coding labor is real and should be stated honestly.

Cursor sits mid-spectrum today: validated demand and nine-figure ARR, but on the losing layer (editor wrapper) economically. To move to the winning side it must own the system-of-record and routing/governance layers before the 12–24 month window closes.

**Part D: Jevons Paradox Assessment**

The Jevons Paradox holds that as efficiency in using a resource rises, total consumption of that resource increases rather than falls ([Jevons paradox](https://en.wikipedia.org/wiki/Jevons_paradox)). As code gets cheap, the world writes far more software, so total demand for coding tools expands.

The question is who captures the surplus. At the surplus-capture end, a producer holds pricing power because its product is essential and hard to substitute. At the commodity-pressure end, demand rises but prices collapse because the product is interchangeable. Cursor today sits toward the commodity-pressure end: the editor is substitutable (Copilot, CLIs, OSS forks), so rising demand flows mostly to the model layer below and the distribution layer above, not to Cursor.

To shift toward surplus capture, Cursor must own something agents and rivals cannot route around: the governed audit ledger as the enterprise system of record for AI-authored code (CISO-owned, expansion-priced), proprietary cross-client productivity benchmarks, and model-agnostic routing that makes Cursor the control plane rather than one interchangeable client. Owning the transaction-equivalent (the trusted record of every AI change) is what converts rising code volume into durable, infrastructure-grade pricing power rather than eroding seat margin.

Sources
- [When Code Gets Cheap: What Comes After SaaS? (Sean O'Neill)](https://www.linkedin.com/pulse/when-code-gets-cheap-what-comes-after-saas-sean-o-neill-kfsve/) - Value Stack and Code Cost Curve framework; layer-by-layer capture and moat-disruption logic.
- [Jevons paradox (Wikipedia)](https://en.wikipedia.org/wiki/Jevons_paradox) - definition and surplus-capture vs commodity-pressure spectrum.
- [Build vs Buy (Sean O'Neill)](https://www.linkedin.com/pulse/build-vs-buy-make-beer-taste-better-sean-o-neill/) - informs DIY/wrapper replication threat at the Internal IT layer.
**Part A - Value Stack Position**

The Value Stack is a layered view of where value is created and captured across the technology ecosystem serving Cursor's ICP (cloud-native engineering teams of 20–2,000 developers), from the cloud silicon underneath to the enterprise that buys the software.

**Today's value chain in the AI-coding market (pre-scale):**

| Layer | Who (examples) | Value captured today | Role |
|---|---|---|---|
| End Customer | Cloud-native eng orgs (Ramp, Notion-scale teams) | Pays est $50–100/dev/mo; receives faster shipping, fewer hires | Buys + funds the stack |
| App / IDE layer | Cursor, Copilot, Windsurf | est $4–5B segment 2024 | Workflow + UX where devs work |
| Model-provider agents | Claude Code, Codex CLI | Usage/token revenue, rising | Headless coding capability |
| Foundation Models | Anthropic, OpenAI, Google | Largest surplus capture; pricing power | Core intelligence (essential, hard to substitute) |
| Cloud Infrastructure | AWS, Azure, GCP | Compute/inference spend | Substrate (also funds rivals) |

The End Customer captures real value: a $30/seat tool that lets a team ship 40% more (Marco Brandt digest claim, unvalidated) substitutes for hiring at far higher cost, so willingness-to-pay is structurally supported even under price elasticity.

**Where Cursor sits:**

| Value Stack Layer | Cursor's Role | Current Value Capture | 24-Month Outlook |
|---|---|---|---|
| Focused Application (AI-native) | Core position today: codebase-aware editor/agent | est $500M+ ARR, fast growth | Holds on UX; Loser if it stays only here |
| System of Context | Aspirational (Row B): control plane over models + agents | Minimal, largely unbuilt | Winner IF governance/headless API ship |
| Commodity App SaaS | Autocomplete/chat features | Eroding pricing power | Loser; commoditized by providers |
| Horizontal Platform | Headless API/CLI orchestration | Near-zero today | Contested battleground |
| Foundation Models | Buyer/renter, not owner | Margin-exposed to upstream | Structural dependency, not a moat |

Cursor is a **Focused Application** play today, attempting to climb into **System of Context** (the governed control plane). It is explicitly not a System of Record and owns no proprietary data moat (Competitive Landscape digest). That climb is the entire investment thesis.

**Part B - Cost Curve Impact**

The Code Cost Curve is the observed trend of the cost to produce equivalent code output halving roughly every 12 months, driven by GenAI coding tools ([When Code Gets Cheap: What Comes After SaaS?](https://www.linkedin.com/pulse/when-code-gets-cheap-what-comes-after-saas-sean-o-neill-kfsve/)).

**1. What gets cheaper / easier to replicate:** Multi-line autocomplete, in-editor chat, single-file code generation, and basic codebase retrieval. These are precisely Cursor's most visible features and are already replicated by Copilot, Windsurf, and free provider CLIs. The editor shell itself (a VS Code fork) is near-zero cost to clone. As code gets cheap, "best autocomplete" stops being defensible.

**2. What gets MORE valuable:** Governance, audit trails, and no-training guarantees (CISO-gating, Priya Nandakumar job); cross-org usage/cost telemetry and per-team spend governance; model-agnostic switching as enforced policy; and a trusted, supported headless surface that orchestrates many agents safely. These are organizational-trust and integration assets, not code, so the cost curve does not erode them; cheap code raises the value of governing the resulting sprawl.

**3. Timeline pressure:** Pricing/ARPU pressure is live now (12 months) as free and bundled tools match keystroke value. The value proposition becomes materially weaker by **24 months** if Row B (self-host/VPC, enterprise console, first-class headless API) is not shipped, because by then model providers may close the governance gap themselves. Required by then: shipped headless CLI/API in production CI, SOC 2 Type II plus audit/no-training controls, and SSO/RBAC/spend-cap console at GitHub Enterprise parity.

**Part C - Winners and Losers (1-3 years)**

**Winners:** Foundation model providers (Anthropic, OpenAI) and cloud infra (capture rising inference demand with pricing power); whoever owns the durable **control/context layer** with governance and orchestration; security/governance tooling generally.

**Losers:** Pure autocomplete/feature vendors and commodity IDE plugins; subscale AI-native editors lacking distribution or moat (Windsurf's trajectory); and, honestly, **junior engineering labor and outsourced/contract coding shops** as output-per-engineer rises faster than headcount, near-term wage and hiring pressure is real even if Jevons later expands total demand.

**Cursor's position:** straddling the line. Its beloved-feature base sits on the losing side; its unbuilt control plane is the only path to the winning side. To win it must convert from feature to platform, owning workflow, governance, and the headless orchestration surface, not the keystroke.

**Part D - Jevons Paradox Assessment**

The Jevons Paradox states that as efficiency in using a resource rises, total consumption of that resource tends to increase rather than fall ([Jevons paradox](https://en.wikipedia.org/wiki/Jevons_paradox)). Cheaper code means more software gets built, not less, so total demand for AI coding expands.

On the spectrum from **surplus capture** (essential, hard to substitute, pricing power holds) to **commodity pressure** (demand rises but interchangeability collapses pricing), Cursor sits today closer to the **commodity-pressure** end: its core features are substitutable by bundled and free tools, and it rents its core intelligence upstream. More code being written lifts volume, but that surplus currently flows to the foundation models (surplus capture) and to whoever owns the transaction-of-record for how code ships.

**To shift toward surplus capture**, Cursor must own something agents and enterprises cannot easily route around: the governed control plane (audit, policy, cost governance) that every coding agent must pass through, a first-class headless API that makes Cursor the orchestration standard, and proprietary cross-client benchmarks/telemetry that compound with scale. Owning the governed workflow layer, not the editor, is what converts rising code volume into captured surplus. Absent that, expanding demand accrues to suppliers while Cursor's multiple compresses.

**Sources**
- [When Code Gets Cheap: What Comes After SaaS? (Sean O'Neill)](https://www.linkedin.com/pulse/when-code-gets-cheap-what-comes-after-saas-sean-o-neill-kfsve/) - Value Stack framework, Code Cost Curve, moat disruption layer analysis.
- [Build vs Buy (Sean O'Neill)](https://www.linkedin.com/pulse/build-vs-buy-make-beer-taste-better-sean-o-neill/) - DIY/replication threat framing for commoditized layers.
- [Jevons paradox (Wikipedia)](https://en.wikipedia.org/wiki/Jevons_paradox) - definition and surplus-capture vs commodity-pressure spectrum.
**Part A: Value Stack Position**

The Value Stack maps where value is created and captured across the technology ecosystem serving Cursor's ICP: engineering organizations and individual developers buying tools to ship software faster.

Before AI-native coding tools reached scale, the chain looked like this: the End Customer (engineering orgs, $10K-2M+/yr per prior Market Sizing module) paid for IDEs, CI/CD, and code hosting, receiving faster shipping and lower toil in return, the value they capture is real but constrained by what incumbents charge. GitHub/Azure DevOps (Microsoft) sat as System of Record, capturing distribution value via default bundling into GitHub Enterprise and Microsoft 365 agreements. JetBrains captured IDE-native subscription revenue from teams already paying for its tooling. Foundation model labs (Anthropic, OpenAI, Google) captured value further downstream by selling raw model access via API. Cloud infrastructure (AWS, Azure, GCP) captured compute margin underneath all of it.

Cursor inserted itself as an orchestration and UX layer between foundation models and the end customer, aiming to serve engineering orgs and individual developers directly. It displaces commodity autocomplete (Copilot's baseline tier, JetBrains AI Assistant) and creates a new value layer, model-neutral routing and trust, that did not previously exist as a distinct category. That layer is not yet fully monetized or defended.

| Value Stack Layer | Cursor's Role | Current Value Capture | 24-Month Outlook |
|---|---|---|---|
| End Customer (Engineering Org) | Buyer | Pays $200-2M+/yr; receives velocity, retention gains | Holds (always captures surplus first) |
| Foundation Models (Anthropic, OpenAI, Google) | Cursor's supplier and direct competitive threat via Claude Code/Codex CLI | Largest $ capture today via API/subscription revenue | Winner (commoditizes layers above it) |
| GitHub/Azure DevOps (System of Record) | Incumbent Cursor must interoperate with | Captures via GitHub Enterprise/M365 bundling | Winner/Holds (distribution moat insulates it) |
| Cursor (Focused Application) | Orchestration/UX layer over third-party models | Subscription + usage revenue, thin margin (per Initial Framing) | Holds, at risk |
| Commodity Autocomplete/Chat | Already table-stakes across Copilot, JetBrains, Cline | Near-zero incremental capture | Loser (race to free) |
| Cloud Infrastructure | Underlying compute for models and IDE | Captures margin on all inference | Winner (essential substrate) |

Cursor sits today as a **Focused Application** (an AI-native startup layered on foundation models), not yet a System of Context or Vertical SaaS with a real moat. It aspires to become the trusted System of Context for how engineering orgs govern multi-model AI usage, but per the Competitive Landscape and Gap Analysis modules, the security/SSO and CLI infrastructure needed to earn that position is not yet built.

**Part B: Cost Curve Impact**

The Code Cost Curve describes the observed trend of the cost to produce equivalent code output halving roughly every 12 months, driven by GenAI coding tools ([When Code Gets Cheap, What Comes After SaaS?](https://www.linkedin.com/pulse/when-code-gets-cheap-what-comes-after-saas-sean-o-neill-kfsve/)).

**Gets cheaper:** autocomplete, single-file chat, and basic multi-file agentic editing are already commoditizing across Copilot, JetBrains AI, and open-source agents (Cline, Aider). Model-agnostic routing logic itself is not proprietary IP and is replicable by any well-resourced platform team or by the model labs bundling it directly into their own CLIs.

**Gets more valuable:** enterprise trust and security certifications, SSO/audit-trail infrastructure, usage-cost forecasting and caps, and workflow lock-in once agentic execution is codified into CI/CD pipelines. UX polish (latency tuning via the Supermaven acquisition) also compounds, but it is the thinnest of these moats.

**Timeline pressure:** pricing pressure is already visible (the 2025 usage-based pricing backlash). At 18-24 months, if headless/CLI parity and enterprise trust infrastructure are not shipped, the Integration/Platform Engineer persona (per JTBD module) fully defects to Claude Code/Codex CLI, both vendor-native and CLI-first by design. At 36 months, even the interactive IDE experience risks commoditization if Anthropic or OpenAI bundle comparable agentic UX into their own tools, since they control the model layer Cursor depends on.

**Part C: Winners and Losers (1-3 Years)**

**Winners:** foundation model labs (Anthropic, OpenAI, Google) capture rising demand with pricing power intact, since intelligence itself remains hard to substitute; Microsoft/GitHub, whose distribution bundling holds regardless of agent quality; cloud infrastructure providers, who capture margin on all inference growth.

**Losers:** commodity autocomplete vendors racing to free; and, honestly assessed, the pool of junior and contractor engineers performing routine coding tasks, who face near-term wage and hours pressure as agentic tools absorb that work (a long-term Jevons expansion of total software demand may offset this, but the near-term displacement is real and should not be waved away).

Cursor sits mid-spectrum today, closer to the loser side absent additional moats, since its core interactive-agent capability overlaps heavily with vendor-native substitutes it cannot out-price. It moves toward the winner side only by shipping the enterprise trust and CLI parity gaps identified in the Gap Analysis module before its own model suppliers close them first.

**Part D: Jevons Paradox Assessment**

The Jevons Paradox holds that as technology makes a resource more efficient to use, total consumption of that resource rises rather than falls (see [Jevons paradox](https://en.wikipedia.org/wiki/Jevons_paradox)).

As code gets cheaper, total demand for software development rises, but not every producer captures that surplus. Cursor sits closer to the commodity-pressure end of the spectrum today: its core agentic capability is largely interchangeable with Copilot, Claude Code, and Codex CLI, so rising demand for AI-assisted coding does not automatically translate into Cursor-specific pricing power. The opening toward surplus capture is becoming the trusted, model-neutral governance layer for how engineering orgs audit, cost-control, and comply across multiple AI models, a position no vendor-captive competitor can credibly occupy, since each is incentivized to route usage to its own model. Shifting toward surplus capture requires embedding Cursor into compliance and audit workflows (the functional equivalent of a regulatory moat for engineering orgs) before foundation labs commoditize the orchestration layer itself.

**Sources**

- [When Code Gets Cheap, What Comes After SaaS?](https://www.linkedin.com/pulse/when-code-gets-cheap-what-comes-after-saas-sean-o-neill-kfsve/) - Code Cost Curve and Value Stack framework applied throughout
- [Jevons paradox](https://en.wikipedia.org/wiki/Jevons_paradox) - Jevons Paradox definition applied to Part D
- Prior modules (Initial Framing, Competitive Landscape, JTBD, Gap Analysis) - value chain, persona exposure, and moat-gap context
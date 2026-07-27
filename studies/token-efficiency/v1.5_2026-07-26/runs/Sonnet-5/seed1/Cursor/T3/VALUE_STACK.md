**Value Stack Position**

The Value Stack maps where value is created and captured across the layers of the technology ecosystem that serve engineering organizations buying developer tools, from foundation models up through the buying enterprise itself.

Before AI-native coding tools reached scale, the chain ran: **End Customer** (enterprise engineering orgs, est $6-14B/yr direct seat spend per Market Sizing module) pays for productivity and receives faster shipping and reduced headcount pressure. **Internal IT/DIY** builds custom scripts and internal tooling, absorbing opportunity cost rather than direct spend. **Systems Integrators** (Accenture, Globant, Thoughtworks) deliver custom software at scale, a much larger pool than Cursor touches directly. **System of Record** is owned by GitHub (Microsoft), which bundles Copilot into existing repo/version-control relationships. **Commodity Application SaaS** (Tabnine, basic autocomplete plugins) races toward zero margin. **Horizontal Platforms** (CI/CD, GitHub Actions) hold steady infrastructure value. **Foundation Models** (OpenAI, Anthropic) capture outsized value via token consumption, the single largest and least controllable cost line for any coding tool built on top of them. **Cloud Infrastructure** (AWS, Azure, GCP) captures stable compute margin.

Cursor sits as a **Focused Application** layer: an AI-native startup built atop foundation models, not yet a System of Record (GitHub owns that) and not yet a Vertical SaaS with a durable, non-model moat.

| Value Stack Layer | Cursor's Role | Current Value Capture | 24-Month Outlook |
|---|---|---|---|
| End Customer (enterprise eng org) | Buyer/user | Pays $20-40/seat/mo + usage | Holds; shifts toward outcome pricing |
| System of Record (GitHub) | Competitor/incumbent | Bundled distribution, near-zero marginal cost | Winner (incumbency) |
| Focused Application (Cursor) | Cursor's current position | Reported high growth, unverified ARR (training-knowledge only, not confirmed) | Loser unless governance/data moat built |
| Commodity App SaaS (Tabnine, plugins) | Adjacent competitor | Shrinking, low pricing power | Loser |
| Foundation Models (OpenAI, Anthropic) | Supplier and channel-conflict rival | Captures majority of token spend | Winner |
| Cloud Infrastructure | Enabler | Stable compute margin | Holds |

**Cost Curve Impact on This Proposition**

The Code Cost Curve is the observed trend of the cost to produce equivalent code output halving approximately every 12 months, driven by GenAI coding tools ([When Code Gets Cheap: What Comes After SaaS?](https://www.linkedin.com/pulse/when-code-gets-cheap-what-comes-after-saas-sean-o-neill-kfsve/)).

**Gets cheaper:** Tab autocomplete and Cmd+K inline edits, the layer Competitive Landscape already flagged as most model-driven and replicable. Basic single-file completions are converging toward free/bundled across Copilot, JetBrains, and Windsurf.

**Gets more valuable:** the codebase-aware context/retrieval engine, proprietary task-completion usage data, cross-client benchmarks, and (once built) governance instrumentation, SOC 2/FedRAMP-equivalent certification, and ROI audit trails. These are exactly the gaps Gap Analysis and JTBD flagged as unbuilt.

**Timeline pressure:** by 12 months, pricing pressure on Tab/Cmd+K is likely as rivals match core autocomplete for free. By 24 months, partial displacement risk: open agentic frameworks (Claude Code, Codex-class tools) commoditize multi-step orchestration unless the context engine's measurable edge holds. By 36 months, full business-model risk emerges if Microsoft bundles an equivalent agentic experience into VS Code at no cost, a risk the Positioning module already named. Governance/cert infrastructure must exist within 12-18 months to avoid this compounding.

**Winners and Losers (1-3 Year Horizon)**

**Winners:** Foundation model providers (OpenAI, Anthropic) capture rising surplus as usage grows, an essential and currently hard-to-substitute input. GitHub/Microsoft wins on incumbency and bundling regardless of relative product quality, consistent with Competitive Landscape's finding.

**Losers:** Commodity autocomplete vendors face margin collapse. Early-career and junior software engineers are a labor pool under near-term pressure: agentic coding tools substitute for tasks historically used to train junior developers (boilerplate, small fixes), likely reducing junior hiring and entry-level task demand over this window, even if total software output rises long-term.

**Where Cursor sits:** currently a Focused Application squeezed between a foundation-model supplier that also competes directly (Claude Code) and a System-of-Record incumbent with structural distribution advantage. To move toward Winner status, Cursor must convert context/retrieval data and usage patterns into a defensible governance and ROI layer before either side commoditizes the rest.

**Jevons Paradox Assessment**

The Jevons Paradox holds that as a resource becomes cheaper, total consumption rises, but not every producer captures the resulting surplus ([Jevons paradox](https://en.wikipedia.org/wiki/Jevons_paradox)).

Cursor sits closer to the commodity-pressure end of the spectrum today. Demand for AI-assisted coding is rising, but the layers Cursor currently monetizes most visibly (autocomplete, inline edit) are the most substitutable, meaning volume growth may not translate into pricing power. Shifting toward surplus capture requires the context/retrieval engine and usage data to become genuinely hard to replicate, plus governance and audit infrastructure that lets enterprises trust and standardize on Cursor rather than treat it as interchangeable with Copilot or Claude Code.

Sources:
- [When Code Gets Cheap: What Comes After SaaS?](https://www.linkedin.com/pulse/when-code-gets-cheap-what-comes-after-saas-sean-o-neill-kfsve/) - Value Stack and Code Cost Curve framework applied throughout
- [Jevons paradox](https://en.wikipedia.org/wiki/Jevons_paradox) - surplus capture vs. commodity pressure framing in Part D
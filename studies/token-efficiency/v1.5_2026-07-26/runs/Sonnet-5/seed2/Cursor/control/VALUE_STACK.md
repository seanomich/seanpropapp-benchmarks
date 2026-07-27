**Part A: Value Stack Position**

The Value Stack maps where value is created and captured across the technology layers serving Cursor's ICP, from raw model intelligence up through the tools engineering organizations actually buy and use daily.

Before AI-native coding tools reached scale, value in this chain concentrated in three places. The **End Customer** (the engineering organization, represented by budget holders like the VP Engineering/CTO persona) paid roughly $19–39/seat/month for Copilot-style autocomplete or $0 via GitHub bundling, and received modest productivity gains, maybe 10-15% faster completion of boilerplate. **Foundation Models** (Anthropic, OpenAI, Google) captured the largest and fastest-growing pool, tens of billions in enterprise API and subscription revenue, by owning the underlying intelligence. **Horizontal Platforms** (GitHub, Azure DevOps, JetBrains licenses) captured recurring distribution rents by owning the IDE and repo layer incumbents were locked into. Systems Integrators captured services revenue helping enterprises stitch these together, but were a minor player in this specific chain. Cursor's entry displaced the assumption that "coding assistant" meant a single-vendor autocomplete plugin, creating a new **Focused Application** layer that aggregates multiple foundation models behind one interactive UX, and is now attempting to extend upward into governance and audit, a layer that did not previously exist as a paid line item.

| Value Stack Layer | Cursor's Role | Current Value Capture | 24-Month Outlook |
|---|---|---|---|
| End Customer (Engineering Org) | Buyer; pays per-seat plus usage | Receives velocity gains, est 15-30% on multi-file tasks per JTBD interviews (hypothetical, unvalidated) | Winner: captures more output per dollar as tool costs fall |
| Foundation Models (Anthropic, OpenAI, Google) | Cursor's suppliers and direct competitors via Claude Code, Codex CLI | est tens of billions in enterprise/API revenue; growing fastest in the chain | Winner: pricing power holds; they set Cursor's cost base and can bypass it |
| Focused Applications (Cursor today) | Multi-model aggregator, interactive edit layer | est low single-digit billions ARR range across category (unverified, per Initial Framing) | Holds short-term, at risk 24mo without a defensible layer above raw generation |
| Horizontal Platforms (GitHub, JetBrains, Azure DevOps) | Distribution and bundling incumbents | Large recurring seat revenue via existing EAs | Winner near-term: bundling power, especially Microsoft, compresses Cursor's SAM |
| Vertical SaaS / System of Record (internal tooling, Jira, ServiceNow-class systems) | Adjacent, not directly displaced by coding agents | Stable, protected by workflow lock-in and data gravity | Holds: not exposed to the code cost curve directly |
| Commodity Application SaaS (thin autocomplete wrappers, undifferentiated forks) | Cline, generic VS Code forks | Small, fragmented, low willingness-to-pay | Loser: fully commoditized as frontier models improve for free |
| Cloud Infrastructure (compute for training/inference) | Enables all layers above | Massive, growing with usage-based agent workloads | Winner: demand grows regardless of who wins the application layer |

Cursor sits today as a **Focused Application** with early, unproven ambitions toward **System of Record/Context** for AI-authored code. It is not yet a Vertical SaaS with a real moat (per Competitive Landscape, its defensibility is unconfirmed) and it is structurally incapable of becoming a pure Foundation Model play, since its own suppliers hold that layer.

**Part B: Cost Curve Impact on This Proposition**

The [Code Cost Curve](https://www.linkedin.com/pulse/when-code-gets-cheap-what-comes-after-saas-sean-o-neill-kfsve/) describes the observed trend of the cost to produce equivalent code output halving roughly every 12 months, driven by GenAI coding tools.

**What gets cheaper:** interactive tab-completion, basic multi-file editing, and single-shot code generation, already commoditized across Copilot, Windsurf, and Cline using the same underlying frontier models (established in Competitive Landscape; not re-argued here). As Foundation Models improve their own coding-specific fine-tunes, the "fast apply" latency edge Cursor currently holds narrows further.

**What gets more valuable:** cross-model attribution and audit trails, enterprise trust infrastructure (SOC 2-mapped, exportable, board-grade reporting), years of codebase-embedding and session data that improve context quality, and multi-model routing relationships that let a buyer arbitrage cost and quality across labs without re-platforming. None of these are commoditized by cheaper raw generation; several become more valuable precisely because generation itself is cheap and undifferentiated.

**Timeline pressure:** At 12 months, pricing pressure on interactive editing is already live (free/bundled tiers). At 24 months, per the Gap Analysis, Cursor's enterprise premium-pricing thesis requires the audit/attribution layer to be built and credible in procurement diligence, or the value proposition weakens materially against free-bundled Copilot and first-party CLI agents. At 36 months, if Anthropic or OpenAI ship native governance features across their own agent surfaces, Cursor's intermediation rationale largely disappears.

**Part C: Winners and Losers (1-3 Year Horizon)**

**Winners:** Foundation Model labs (own the compressing input cost and the fastest-growing revenue pool); the End Customer (captures more output per dollar spent); Cloud Infrastructure providers (usage-based agent workloads increase compute demand regardless of which application layer wins).

**Losers:** Commodity autocomplete wrappers with no proprietary data or trust layer; and the junior/mid-level engineering labor pool, whose repetitive, boilerplate-heavy tasks are the most directly substituted by agentic coding tools in this 1-3 year window. This displacement pressure on entry-level engineering hiring and hours is real and near-term; Jevons Paradox dynamics (cheaper software development expanding total demand for engineers) are a longer-horizon, less certain offset.

Cursor sits precariously between these poles today: differentiated enough to avoid the Commodity Application category, but not yet holding a proven moat above raw generation. To move toward the winning side, it must convert the audit/governance layer from aspiration (per Gap Analysis) into shipped, procurement-credible infrastructure before its own suppliers close that gap natively.

**Part D: Jevons Paradox Assessment**

The [Jevons Paradox](https://en.wikipedia.org/wiki/Jevons_paradox) holds that as technology makes a resource more efficient to use, total consumption of that resource tends to rise rather than fall.

As code gets cheaper to produce, total software output and total developer-tool spend should rise, not shrink, consistent with Cursor's SOM growth path in Market Sizing. The question is who captures that surplus. Cursor today sits closer to the commodity-pressure end of the spectrum: its most-used capability (interactive multi-file editing) is easily replicated by suppliers and open-source alternatives, meaning rising demand for AI coding does not automatically translate into rising Cursor revenue or pricing power. Shifting toward surplus-capture economics requires owning something rising demand cannot bypass, the governed record of AI-authored code that procurement, compliance, and engineering leadership all need regardless of which model did the work. Absent that, Cursor benefits from the tide but does not control it.

**Sources**
- [When Code Gets Cheap, What Comes After SaaS?](https://www.linkedin.com/pulse/when-code-gets-cheap-what-comes-after-saas-sean-o-neill-kfsve/) - Code Cost Curve definition and Value Stack framework applied throughout Parts A and B.
- [Jevons paradox, Wikipedia](https://en.wikipedia.org/wiki/Jevons_paradox) - definition applied in Part D.
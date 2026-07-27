**The Value Stack represents** a layered view of where value is created and captured in the technology ecosystem serving Cursor's ICP (digital-native engineering teams), from cloud infrastructure at the base to the enterprise buyer at the top.

**PART A - Value Stack Position**

**Current value chain (today, pre-scale).** End Customer: the enterprise engineering org (50–2,000 devs) pays est $300–500/dev/yr for AI coding and receives higher merged-PR throughput without proportional hiring. Internal IT/DIY: minimal real threat (no org rebuilds an IDE). Focused Applications: Cursor, Windsurf, Replit capture the AI-native editor layer. Commodity Assistant SaaS: GitHub Copilot, est $1B+ run-rate, bundled into Microsoft estates. Foundation Models: Anthropic, OpenAI capture the inference layer Cursor pays into (the surplus-capturing "foundry" of this stack). Cloud Infra: AWS/Azure/GCP, the utility base. Cursor's overlay: it serves the enterprise buyer and senior engineer, displaces standalone Copilot seats, and creates a new layer (codebase context/retrieval + multi-model governance) above interchangeable inference.

| Value Stack Layer | Cursor's Role | Current Value Capture | 24-Month Outlook |
|---|---|---|---|
| End Customer (eng org) | Buyer | est $300–500/dev/yr | Holds (demand rises) |
| Focused App (AI-native IDE) | Core position | est $500M+ ARR | Winner if substrate ships; Loser if pass-through |
| Codebase Context/Retrieval | New layer Cursor creates | Embedded in seat price | Winner (hard to replicate) |
| Commodity Assistant (Copilot) | Displaces / competes | est $1B+ bundled | Holds (bundle protects) |
| Model-provider CLIs (Claude Code, Codex) | Supplier + competitor | Usage-based | Winner (cost-structure edge) |
| Foundation Models | Upstream input | Margin-setting | Winner (surplus capture) |
| Cloud Infra | Utility base | Commodity | Holds |

**Where Cursor sits today:** a Focused Application play (AI-native IDE) attempting to become a Vertical-SaaS-with-real-moats play via the context/retrieval layer and governance. It is not a System of Record yet; the codebase index is a candidate System of Context, which is the most defensible position available to it.

**PART B - Cost Curve Impact**

**The Code Cost Curve** is the observed trend of the cost to produce equivalent code output halving roughly every 12 months, driven by GenAI coding tools ([When Code Gets Cheap: What Comes After SaaS?](https://www.linkedin.com/pulse/when-code-gets-cheap-what-comes-after-saas-sean-o-neill-kfsve/)).

**1. What gets cheaper.** The chat/agent loop that wraps frontier inference, raw code generation and autocomplete, single-file edits, and boilerplate refactors. These are exactly what a model-provider CLI delivers natively and cheaper, collapsing the thin pass-through layer where Cursor resells inference.

**2. What gets MORE valuable.** Proprietary codebase retrieval quality on large monorepos; multi-model neutrality (route to the best/cheapest model as prices fall); governance (audit logs, policy, residency) that lets a CISO sanction agent actions; bottoms-up distribution and developer brand; and trusted, provable agent action trails. As generation trends toward zero, control and context, not generation, hold price.

**3. Timeline pressure.** Pricing pressure is live now (12 months), concentrated on the price-elastic prosumer tier. The materially-weaker point is **24 months**: if labs make their CLIs enterprise-governable before Cursor ships a first-class governable agent API plus deeper Composer-class models, the wedge thins to UX gloss. Must be in place by then: governance at incumbent parity, a programmatic agent surface, and enough in-house inference to defend gross margin.

**PART C - Winners and Losers (1-3 Year Horizon)**

**Winners:** Foundation-model providers (surplus capture on essential, hard-to-substitute inference); model-provider CLIs (cost-structure advantage as suppliers); the bundled incumbent Copilot (Microsoft distribution insulates pricing); and Cursor itself **if** it owns the context-plus-governance substrate. The codebase-context and governance layers gain pricing power as generation commoditizes.

**Losers:** Pure pass-through assistant wrappers with no proprietary context or governance; the price-elastic prosumer tier across all vendors; standalone autocomplete-only tools; and, as labor substitution, the marginal hours of junior/routine coding work (near-term wage and hiring pressure on entry-level engineering tasks, 12–24 months). Jevons dynamics may expand total software demand and reverse this longer term, but near-term displacement of routine coding hours is real.

**Where Cursor sits:** straddling the line. Its editor and distribution are winning assets; its dependence on competitors' models and unshipped governable agent API are losing exposures. To land on the winning side it must convert the codebase index into a defended System of Context and ship governance before the labs do.

**PART D - Jevons Paradox Assessment**

**The Jevons Paradox** states that as efficiency of using a resource rises, total consumption of that resource tends to increase rather than fall ([Jevons paradox](https://en.wikipedia.org/wiki/Jevons_paradox)). Cheaper code means more code written, not less.

Cursor sits **mid-spectrum, currently drifting toward commodity pressure.** Total demand for AI-generated code is rising fast, but the surplus risks flowing past Cursor to the surplus-capturing layer (foundation models) and to interchangeable CLIs, because Cursor's most-exposed surface (the inference wrapper) is substitutable. A product is in surplus-capture economics when it is essential and hard to substitute; Cursor's editor UX is loved but copyable, so volume growth alone does not guarantee pricing power.

**To shift toward surplus capture,** Cursor must make the layer it owns non-substitutable: proprietary codebase context/retrieval that demonstrably beats single-model CLIs, governance that becomes the sanctioned control plane for every agent action (so the buyer cannot rip it out without losing audit and policy), and enough proprietary inference to escape pure pass-through margins. If it owns the transaction-equivalent (the governed, multi-model workflow every PR flows through), rising code volume accrues to Cursor. If it remains a premium skin on commodity inference, volume rises while price collapses, the airline end of the spectrum.

**Investor bottom line:** defensibility is currently unresolved and time-bound. The thesis is a platform multiple only if the context-plus-governance substrate ships inside 24 months; absent that, the Jevons surplus flows to suppliers and the multiple compresses toward a commoditizing-tool comp.

Sources:
- [When Code Gets Cheap: What Comes After SaaS? (S. O'Neill)](https://www.linkedin.com/pulse/when-code-gets-cheap-what-comes-after-saas-sean-o-neill-kfsve/) - Value Stack and Code Cost Curve layer-by-layer framing
- [Jevons paradox](https://en.wikipedia.org/wiki/Jevons_paradox) - surplus-capture vs commodity-pressure spectrum
- [Anthropic Claude Code](https://www.anthropic.com/claude-code) - model-provider CLI cost structure
- [GitHub Copilot](https://github.com/features/copilot) - bundled incumbent distribution (marketing-sourced)
- Prior modules (Competitive Landscape, JTBD, Gap Analysis) - disintermediation flank, agent-API gap, substrate thesis
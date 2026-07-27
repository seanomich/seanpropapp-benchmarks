Value Stack (Digital): a layered view of where technology and services capture economic value across Cursor's ICP, engineering organizations building and shipping software, from raw compute up through the tools developers touch daily.

Before AI-native coding at scale, the stack looked like this: **End Customer** (engineering orgs) pay est $10-39/seat/mo for IDE/dev tools plus salaries for engineers, and receive shipped software, the core value they transact for. **System of Record** (GitHub/Microsoft) captures est $1-2B+ annually by owning source control and CI/CD data gravity. **Foundation Models** (OpenAI, Anthropic, Google) capture growing API revenue by supplying raw intelligence. **Cloud Infrastructure** (AWS, Azure, GCP) captures compute spend regardless of who wins the application layer. **Commodity Application SaaS** (linters, basic autocomplete) captures shrinking value as free/open alternatives proliferate. Cursor overlays this stack as a **Focused Application**: it displaces commodity autocomplete tools and thin ChatGPT-wrapper competitors, and aims to displace incumbent IDE assistants (Copilot) by capturing the interactive developer workflow, but it does not yet own System of Record (GitHub does) or Foundation Model economics (it resells Anthropic/OpenAI compute).

| Value Stack Layer | Cursor's Role | Current Value Capture | 24-Month Outlook |
|---|---|---|---|
| End Customer (engineering orgs) | Buyer, captures velocity/productivity gains | Value realized as output, not spend | Winner (gains outpace tool cost) |
| Foundation Models (OpenAI, Anthropic, Google) | Cursor's supplier and, via CLI tools, its rival | est tens of billions in API/subscription revenue, fastest-growing layer | Winner, and existential threat to Cursor |
| System of Record (GitHub/Microsoft) | Adjacent incumbent, owns repo/CI data gravity | est $1-2B+ (GitHub, bundled into Microsoft) | Holds (bundling advantage, slower agent depth) |
| Focused Applications (Cursor's home layer) | Direct competitor to Windsurf, Devin, Replit Agent | Cursor's reported ARR growth, fastest-scaling but most contested | Holds short-term, at risk without governance moat |
| Commodity Application SaaS (basic autocomplete, thin wrappers) | Cursor displaces this tier | Shrinking rapidly | Loser (near-zero marginal cost to replicate) |
| Internal IT / DIY (platform teams) | Build-vs-buy alternative to Cursor | Opportunity cost, not direct spend | Holds (rises only if Cursor fails on governance) |
| Cloud Infrastructure (AWS, Azure, GCP) | Downstream cost input | Captures compute spend regardless of winner | Winner (demand-agnostic) |

Cursor sits today as a **Focused Application**, not a System of Record and not yet a Vertical SaaS with a real moat. It has strong product-market fit but no data-gravity lock-in comparable to GitHub's repo ownership, which is precisely why the governance/API positioning in prior modules matters: without it, Cursor risks staying a Focused Application indefinitely, the most commoditizable position on this stack.

**Part B: Cost Curve Impact**

The Code Cost Curve: the cost to produce equivalent code output is halving roughly every 12 months, driven by GenAI coding tools ([When Code Gets Cheap: What Comes After SaaS?](https://www.linkedin.com/pulse/when-code-gets-cheap-what-comes-after-saas-sean-o-neill-kfsve/)).

**What gets cheaper:** inline autocomplete quality, single-file chat editing, and basic multi-file agent execution, the exact capabilities Claude Code and Codex CLI already ship for free or near-free as a byproduct of foundation-model subscriptions. Open-source editor forks (Continue.dev, Void) replicate the UI layer at near-zero cost.

**What gets more valuable:** enterprise trust infrastructure (SOC2-equivalent certification, audit trails, data residency), large-codebase indexing tuned on years of usage data, and habitual workflow lock-in among Cursor's existing paid base. None of these compress with the cost curve; certification timelines and trust-building are human and regulatory processes, not code-production processes.

**Timeline pressure:** at 12 months, interactive-tier pricing power erodes further as Copilot, Windsurf, and free CLI tools converge on comparable UX. At 24 months, without a shipped governance and API layer, Cursor's Enterprise-tier differentiation versus Copilot Enterprise materially weakens, per the Gap Analysis's compliance-first critical path. By 36 months, if foundation-model labs bundle governance natively into their own CLI tools, Cursor's core value proposition (editor plus agent) risks reduction to a UX feature rather than a platform, unless the compliance and headless-API moats identified in the Gap Analysis are in place.

**Part C: Winners and Losers (1-3 Year Horizon)**

**Winners:** foundation model labs (capture growing usage regardless of which application wins); cloud infrastructure providers; enterprise buyers (falling tool costs, rising output); GitHub/Microsoft (System of Record bundling advantage holds even as the application layer commoditizes).

**Losers:** commodity autocomplete vendors and thin API wrappers; junior/offshore developer labor pools performing boilerplate and routine implementation work, which faces genuine near-term wage and demand pressure as agentic tools absorb that output, even though Jevons Paradox dynamics may expand total developer demand longer-term; and Cursor itself, if it remains a Focused Application without building the governance/API moat.

**Cursor today** sits in the contested middle: strong distribution, weak durable moat. What must change: ship the certified compliance layer and versioned headless API within 12-24 months (per Gap Analysis MSP decisions) to move from Focused Application toward System of Context for agentic development.

**Part D: Jevons Paradox Assessment**

Jevons Paradox: as technological progress increases the efficiency of resource use, total consumption of that resource tends to rise rather than fall ([Jevons paradox](https://en.wikipedia.org/wiki/Jevons_paradox)).

As code gets cheaper, total demand for software output is rising, more features shipped, more internal tools built. But Cursor currently sits closer to the commodity-pressure end of the spectrum: its interactive layer is substitutable by tools from its own model suppliers, so rising demand does not guarantee Cursor captures the surplus. Shifting toward surplus-capture economics requires owning something agents and enterprises cannot trivially route around, certified compliance status, audit-trail data accumulated over time, and a versioned API that becomes embedded infrastructure in customers' CI/CD pipelines. Absent that, increased coding volume flows through Cursor's editor but the margin flows to whichever layer (foundation models, or GitHub's data gravity) is harder to substitute.

**Sources**
- [When Code Gets Cheap, What Comes After SaaS?](https://www.linkedin.com/pulse/when-code-gets-cheap-what-comes-after-saas-sean-o-neill-kfsve/) - Value Stack and Code Cost Curve framework
- [Build vs Buy](https://www.linkedin.com/pulse/build-vs-buy-make-beer-taste-better-sean-o-neill/) - DIY/Internal IT layer framing
- [Jevons paradox](https://en.wikipedia.org/wiki/Jevons_paradox) - Part D definition
- Prior module outputs (Competitive Landscape, JTBD, Gap Analysis) - Cursor positioning and moat status
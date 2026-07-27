The Value Stack is a layered view of where value is created and captured in the software ecosystem serving Pendo's ICP (product-led software organizations running continuous delivery), from cloud infrastructure at the base to the end customer at the top.

**Part A - Value Stack Position**

Today, before the combined entity is at scale, the chain runs as follows. **End Customer** (enterprise/mid-market software org) pays est $40–200K/year across these tools and receives faster, safer shipping and evidence for what to build next: their value capture is the avoided cost of bad releases and wasted roadmap, easily 10x the tool spend. **Internal IT / DIY** stitches OpenFeature, GrowthBook and warehouse SQL for a "good enough" stack. **Systems Integrators** play a minor role here (low services intensity). **System of Record / Context** is where Pendo's proprietary product-usage data lives. **Focused Applications** are the AI-native experimentation tools (Statsig). **Commodity Application SaaS** is basic flagging and event tracking. **Horizontal Platforms** are the SDK/edge-delivery layer LaunchDarkly monetizes. **Foundation Models / Cloud** sit beneath, captured by OpenAI/Anthropic and the hyperscalers.

| Value Stack Layer | Combined Pendo + LaunchDarkly Role | Current Value Capture | 24-Month Outlook |
|---|---|---|---|
| End Customer (software org) | Buyer of governed ship-measure loop | est $40–200K/yr per account; 10x+ value received | Holds (demand rises) |
| Internal IT / DIY build | Substitute via OpenFeature + warehouse | Low cost, high dwell time | Winner (cheaper to assemble) |
| System of Record / Context | Pendo adoption data + LD release-state data | Core moat; proprietary, sticky | Winner (data compounds) |
| Focused App (experimentation) | The contested overlap wedge | est $1–1.5B category | Loser (Statsig/OpenAI commoditize) |
| Commodity SaaS (basic flags/events) | Entry tier | Eroding pricing | Loser (race to zero) |
| Horizontal Platform (SDKs/edge) | LaunchDarkly reliability-at-scale | est $1.5–2.5B; durable | Holds (reliability still scarce) |
| Foundation Models / Cloud | Consumed, not owned | Captured upstream | Winner (surplus accrues here) |

Precise placement: the combined entity is a **System of Context play wrapped around a Horizontal Platform asset**, not a System of Record and not a Vertical SaaS with structural moats. Its defensibility lives in two layers (proprietary loop data and SDK reliability), not in the focused-application experimentation layer the deal is priced on.

**Part B - Cost Curve Impact**

The Code Cost Curve is the observed trend of the cost to produce equivalent code output halving roughly every 12 months, driven by GenAI coding tools ([When Code Gets Cheap: What Comes After SaaS?](https://www.linkedin.com/pulse/when-code-gets-cheap-what-comes-after-saas-sean-o-neill-kfsve/)).

**1. What gets cheaper to replicate:** basic feature flagging, single-team event dashboards, simple targeting rules, and the manual flag-to-analytics join the Growth Lead does today. A capable team can now generate a "good enough" stitched stack in weeks, not quarters. The experimentation overlay (the deal's intended wedge) is the single most replicable capability.

**2. What gets MORE valuable:** proprietary cross-account adoption data that cannot be synthesized; battle-tested low-latency multi-language SDK reliability at enterprise scale (still genuinely hard); enterprise governance, audit and approval workflows for regulated verticals; and trusted, agent-callable APIs as the surface AI coding agents use to gate their own output. As code gets cheap, the scarce assets are trust, reliability and data, not features.

**3. Timeline pressure:** The experimentation wedge is materially weaker within **12 months** (Statsig pricing plus OpenFeature already here). The broader governed-platform proposition holds for **24–36 months** only if, by month 18–24, two capabilities are in place: a native, supported flag-to-adoption link (the MSP) and a headless, agent-callable control plane that keeps LaunchDarkly's SDK trust intact. Miss those and the deal degrades to two standalone tools competing on price in commoditizing layers.

**Part C - Winners and Losers (1-3 Year Horizon)**

**Winners:** owners of proprietary loop data and reliability-at-scale (a well-integrated Pendo + LaunchDarkly can be here); foundation-model and cloud providers capturing upstream surplus; DIY/open-source assemblers (OpenFeature, GrowthBook) who get cheaper every year; and AI-native tools distributed through model platforms (Statsig-inside-OpenAI).

**Losers:** standalone commodity flag vendors and shallow analytics point tools; the experimentation-overlay category as a standalone paid layer; and, on the labor side, the integration engineers and analytics-plumbing roles whose flag-wiring and data-join work is exactly what cheap code automates first (near-term pressure on hours and headcount, even if Jevons-driven demand expansion eventually rehires them into higher-order governance and reliability work).

**Where the combined entity sits:** straddling the line. The SDK and data assets are on the winning side; the priced-for wedge is on the losing side. To land on the winning side it must shift defensibility from "we join flags and analytics" to "we own the trusted, governed, agent-callable record of what shipped and what it did," and resist letting a UI-first PM culture starve the developer roadmap.

**Part D - Jevons Paradox Assessment**

The Jevons Paradox holds that as a resource becomes more efficient to use, total consumption rises rather than falls ([Jevons paradox](https://en.wikipedia.org/wiki/Jevons_paradox)). As code gets cheap, far more software ships, so total demand for release control and outcome measurement rises sharply. The open question is who captures that surplus.

On the spectrum from surplus-capture (essential, hard to substitute, pricing power holds) to commodity-pressure (interchangeable, pricing collapses despite rising demand), the combined entity sits **in the middle, drifting toward commodity pressure** on its experimentation layer while holding surplus-capture potential on its data-and-reliability layer. More releases means more flags fired and more adoption events logged: good for volume, but volume alone is commodity revenue if the flag is interchangeable.

To shift toward surplus capture, three things must be true: (1) the loop data becomes a cross-account benchmark asset competitors cannot recreate; (2) governance and audit become the trusted, certified standard in regulated verticals, raising switching cost; (3) the platform becomes the default agent-callable control plane for AI-generated releases, so every agent that ships code must transact through it. Own the transaction and the trust, and rising volume converts to pricing power; own only the plumbing, and volume converts to a race to zero.

Sources
- [When Code Gets Cheap: What Comes After SaaS?](https://www.linkedin.com/pulse/when-code-gets-cheap-what-comes-after-saas-sean-o-neill-kfsve/) - Code Cost Curve and Value Stack layer framework
- [Jevons paradox](https://en.wikipedia.org/wiki/Jevons_paradox) - surplus-capture vs commodity-pressure spectrum
- [Statsig](https://www.statsig.com) - evidence of experimentation-layer commoditization via OpenAI distribution
- [OpenFeature](https://openfeature.dev) - SDK standardization compressing the flag layer
- Helmer's 7 Powers: https://7powers.com - durability via proprietary data and reliability rather than feature set
The Value Stack maps where value is created and captured across the technology layers serving Pendo's ICP (mid-market and enterprise SaaS product and engineering teams), from the software buyer down through infrastructure, so we can see which layers gain pricing power as code gets cheap and which lose it.

**Value Chain Map (Pre-Scale, Today)**

End Customer (VP Product/CPO, VP Engineering buying offices) pays est $2.5-3.5B annually into this SAM (per Market Sizing) and receives faster release cycles plus (aspirationally) release-to-impact proof; today they receive these as two disconnected purchases, per JTBD. Internal IT/Platform teams capture value by avoiding build costs but absorb integration labor (SDK maintenance, event-schema reconciliation) that JTBD identified as a real, unpriced cost. Systems Integrators play a minor role here; this is largely self-served, PLG-influenced buying, not consulting-led. Vertical SaaS with Real Moats (Datadog, PagerDuty in observability) sits adjacent, capturing premium pricing on reliability guarantees Pendo does not compete for. Focused Applications (Statsig) and Commodity layers (Unleash, Flagsmith OSS flags) are compressing pricing at the low end, per Competitive Landscape Part B. Horizontal Platforms (AWS, GitHub) and Foundation Models (OpenAI, Anthropic, Google) sit below, capturing infrastructure and coding-assistance spend that indirectly lowers the cost of DIY substitutes for point features.

Pendo's current position: a System of Record for product usage data (PM buying office only). Its projected position with LaunchDarkly integrated aims at System of Context, a layer connecting flag-exposure events to outcome data across two previously separate systems, displacing manual spreadsheet reconciliation and partially displacing standalone Statsig/Unleash if the unified SDK ships.

| Value Stack Layer | Pendo's Role | Current Value Capture | 24-Month Outlook |
|---|---|---|---|
| End Customer (CPO/VP Eng) | Payer, receives partial ROI proof | Pays $15K-100K ACV; receives fragmented reporting today | Holds (value rises only if unification ships) |
| Focused Applications (Statsig) | Direct competitor, API-native bundle | Fast-growing, capturing PLG/engineering-led accounts | Winner (near-term) |
| Commodity Application SaaS (Unleash, Flagsmith) | Substitute for basic flagging | Low ACV, OSS-driven price floor | Winner on adoption, Loser on pricing power |
| System of Record/Context (Pendo+LD target state) | Pendo's aspirational position | Unproven; existing Pendo ACV is the current base | Holds to Winner, contingent on shipped integration |
| Vertical SaaS w/ Real Moats (Datadog, PagerDuty) | Adjacent, not displaced | Premium reliability pricing intact | Holds |
| Horizontal Platforms/Foundation Models (AWS, Anthropic, OpenAI) | Infrastructure enabling cheaper DIY | Massive, growing capture | Winner |
| Internal IT/DIY builds | Substitute at the low end | Labor cost, not license spend | Loser (rising cost of internal build vs. buy) |

Pendo today is a System of Record play (owns the PM's usage-data source of truth) attempting a System of Context move (owning the release-to-outcome correlation). It is not yet a Vertical SaaS with a defensible moat; per JTBD, the moat (cross-customer exposure-to-outcome dataset) is unbuilt.

**Cost Curve Impact**

The Code Cost Curve: the cost to produce equivalent code output is halving roughly every 12 months, driven by GenAI coding tools ([When Code Gets Cheap: What Comes After SaaS?](https://www.linkedin.com/pulse/when-code-gets-cheap-what-comes-after-saas-sean-o-neill-kfsve/)).

What gets cheaper: basic flag toggles, percentage rollouts, and simple event-tracking dashboards, exactly the layer Unleash and internal builds already commoditize (Competitive Landscape Part B). A platform engineering team can now scaffold a working internal flagging service with an AI coding assistant in days, not weeks.

What gets more valuable: the cross-customer dataset correlating exposure to retention at scale (a network-effect asset no single prospect can replicate internally), audited multi-language SDK reliability at enterprise scale, and trust with the platform-engineering persona who controls switching cost. None of these are code artifacts; they are data assets and earned trust, which cheap code cannot substitute for.

Timeline pressure: within 12 months, pricing pressure on point-feature flagging intensifies as OSS and internal DIY absorb the low end. By 24 months, if the unified SDK and identity layer have not shipped (per Gap Analysis, currently an 18-24 month build), Statsig and Unleash's API-native architecture becomes the default for the platform-engineering persona, and Pendo's differentiated claim collapses into two loosely bundled point tools. By 36 months, absent the dataset moat, Pendo's premium pricing versus commodity flagging becomes difficult to defend.

**Winners and Losers (1-3 Years)**

Winners: Foundation model and cloud infrastructure providers (capture rising compute/coding-assist spend regardless of who wins the application layer); OSS/commodity flagging (Unleash) on adoption, though not necessarily on pricing power; Statsig if it ships unified flagging-plus-analytics faster than Pendo integrates LaunchDarkly.

Losers: standalone point-feature vendors with no data moat; internal DIY teams whose build now looks cheaper short-term but carries hidden maintenance labor cost (a Loser dynamic per JTBD's "workaround" cost, not a headcount displacement, since this is software tooling, not a direct labor substitute).

Pendo sits at the pivot: a Winner if the unified dataset and SDK ship inside the 24-month window; a Loser (reduced to a legacy analytics tool facing commodity flagging pressure) if it does not.

**Jevons Paradox**

Jevons Paradox: as a resource becomes cheaper, total consumption of it rises rather than falls ([Jevons paradox](https://en.wikipedia.org/wiki/Jevons_paradox)). As code gets cheaper, more companies ship more releases, increasing total demand for flagging and impact measurement, not less.

Pendo sits closer to the commodity-pressure end today: flagging itself is interchangeable (Unleash, GitLab, Statsig all substitute), so rising release volume does not automatically translate into rising Pendo revenue capture; it can instead flow to whichever vendor is cheapest or most embedded in the deploy pipeline. Movement toward surplus-capture economics requires owning something non-substitutable: the verified cross-customer exposure-to-retention dataset. If that dataset materializes and becomes the reference standard CPOs cite to boards, Pendo shifts toward foundry-like economics, essential and hard to substitute despite rising demand for the underlying capability.

**Sources**

- [When Code Gets Cheap: What Comes After SaaS?](https://www.linkedin.com/pulse/when-code-gets-cheap-what-comes-after-saas-sean-o-neill-kfsve/) - Value Stack and Code Cost Curve framework applied throughout Parts A-B.
- [Jevons paradox](https://en.wikipedia.org/wiki/Jevons_paradox) - definition applied in Part D.
- Prior module outputs (Competitive Landscape, JTBD, Market Sizing, Gap Analysis) provided in-session, used as the evidentiary basis for layer assignments and timeline estimates; no new external research performed this module.
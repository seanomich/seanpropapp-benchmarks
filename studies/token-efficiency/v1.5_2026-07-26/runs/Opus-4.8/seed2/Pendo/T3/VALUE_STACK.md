The Value Stack is a layered view of where value is created and captured in the technology ecosystem serving Pendo's ICP, from raw cloud compute at the base to the enterprise software buyer at the top, with surplus migrating up or down as code costs fall.

**PART A - Value Stack Position**

Current value chain for enterprise product-development tooling, before the combined entity is at scale:

- End Customer (digital-first enterprises, 500-10,000 employees): spend est $200K-1M+ annually across release, analytics, and adoption tooling; receive faster, safer shipping and proof of feature impact. Non-zero capture: they buy because measured releases reduce failed-launch waste worth multiples of license cost.
- Internal IT / DIY (Platform Eng, OSS glue): builds flag-to-data pipelines from GrowthBook, Unleash; captures value as avoided license spend but absorbs maintenance cost.
- Systems Integrators / Pro Services: thin in this category; light implementation revenue.
- Vertical SaaS with Real Moats: not Pendo's lane.
- System of Record / System of Context: LaunchDarkly is the system of record for release state; Pendo is the system of context for product behavior. This is the contested center of the thesis.
- Focused Applications (AI-native): Statsig (now inside OpenAI), agent-native experimentation; rising.
- Commodity Application SaaS: Amplitude, Mixpanel analytics; large but compressing.
- Horizontal Platforms / APIs: hyperscaler-native config (AWS AppConfig, Azure App Config).
- Foundation Models: OpenAI, Anthropic; increasingly upstream of Statsig.
- Cloud Infrastructure: AWS, Azure, GCP; durable surplus capture.

| Value Stack Layer | Pendo + LaunchDarkly Role | Current Value Capture | 24-Month Outlook |
|---|---|---|---|
| System of Record (release state) | LaunchDarkly owns flag/release control | est $150M ARR | Holds (sticky eng incumbency) |
| System of Context (product behavior) | Pendo owns adoption/analytics data | est $200M ARR | Loser if dashboard-only; agents route around |
| Focused Application (experimentation) | Shared seam, contested | Low/compressing | Loser (Statsig native, price to zero) |
| Commodity Analytics SaaS | Pendo competes with Amplitude | Pressured | Loser on price, Holds on governance |
| Horizontal API / control plane | The unified release-plus-data API thesis | est $0 today | Winner if shipped before agents standardize |

Precise placement: today Pendo is a Commodity-to-Context Application play; LaunchDarkly is a System of Record. The investment thesis is a bet on moving up into a Horizontal control-plane API layer, which they do not yet occupy.

**PART B - Cost Curve Impact**

The Code Cost Curve is the observed trend of the cost to produce equivalent code output halving roughly every 12 months, driven by GenAI coding tools ([When Code Gets Cheap: What Comes After SaaS?](https://www.linkedin.com/pulse/when-code-gets-cheap-what-comes-after-saas-sean-o-neill-kfsve/)).

1. What gets cheaper to replicate: a basic feature-flag SDK and toggle UI; a single-team experimentation harness; standard event-tracking dashboards. A capable engineering org can stand up "good-enough" flagging and analytics glue in under 12 months. The toggle and the dashboard are the commoditizing layers.

2. What gets MORE valuable: cross-estate identity, access, and audit (governance an agent cannot improvise); the joined flag-to-adoption-to-revenue attribution data accumulated across clients; the versioned, callable API that agents transact through; trusted rollback guarantees in regulated environments. Proprietary joined data and governance are the surplus-capturing layers.

3. Timeline pressure: experimentation pricing erodes within 12 months (Statsig marginal cost approaching zero). Dashboard-only analytics value materially weakens at 18-24 months as agents query data directly and bypass the UI where Pendo's value is delivered. The non-negotiable: ship the unified, versioned, callable API spanning release control and product data inside ~12 months, with shared SSO, RBAC, and audit, before agents standardize on a competitor substrate. Miss that window and synergy collapses to opportunistic cross-sell.

**PART C - Winners and Losers (1-3 Year Horizon)**

Winners: cloud infrastructure and foundation-model owners (durable upstream surplus); governed control-plane API providers who own the transaction layer agents must call; systems of record with sticky audit requirements (LaunchDarkly's release control). The combined entity can be a winner only if it ships the API layer.

Losers: standalone dashboard analytics vendors competing on UI breadth (Amplitude-style) as agents bypass the interface; pure experimentation point tools as price compresses to zero; OSS-glue maintainers who absorb rising integration burden. Labor displacement, near-term: analytics specialists, BI/dashboard builders, and manual release-coordination roles face wage and hours pressure within 1-3 years as flag-gated auto-rollback and agent-driven querying reduce manual interpretation work. Jevons dynamics (cheaper measurement expands total experimentation demand) may reabsorb some of these roles later, but near-term displacement is real.

Pendo's position today: middle of the spectrum, leaning loser, because its value sits in the commoditizing dashboard layer. To move to the winning side it must convert Pendo data from a dashboard into a callable, governed API joined to LaunchDarkly release state.

**PART D - Jevons Paradox Assessment**

The Jevons Paradox holds that as technology makes a resource more efficient to use, total consumption of that resource rises rather than falls ([Jevons paradox](https://en.wikipedia.org/wiki/Jevons_paradox)). As code gets cheap, total software releases and the demand to measure them will increase sharply.

The spectrum: at one end, surplus capture, where rising demand holds pricing power because the product is essential and hard to substitute; at the other, commodity pressure, where demand rises but pricing collapses because the offering is interchangeable. Pendo today sits closer to the commodity-pressure end: more releases mean more analytics need, but dashboards and flags are increasingly substitutable, so volume growth flows to cheaper or agent-native alternatives rather than to Pendo's margin.

To shift toward surplus capture, the combined entity must own something agents cannot route around: the governed, versioned API that completes the release-to-outcome transaction with trusted audit, plus the proprietary cross-client attribution data that improves with scale. If every one of the multiplying releases must pass through that governed control plane to be safely shipped and provably measured, rising release volume becomes pricing power rather than price pressure. That, and only that, converts the Jevons surge from a threat into the core of the investment return.

Sources
- [When Code Gets Cheap: What Comes After SaaS? — Sean O'Neill](https://www.linkedin.com/pulse/when-code-gets-cheap-what-comes-after-saas-sean-o-neill-kfsve/) - Value Stack framework, Code Cost Curve, and API-as-moat framing.
- [Jevons paradox — Wikipedia](https://en.wikipedia.org/wiki/Jevons_paradox) - definition and surplus-capture vs commodity-pressure spectrum.
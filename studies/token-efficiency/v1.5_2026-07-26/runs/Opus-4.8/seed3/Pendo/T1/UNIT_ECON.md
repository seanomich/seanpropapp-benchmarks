**Value Creation Analysis**
The activity that creates the most value for a combined Pendo + LaunchDarkly customer is not feature flagging and not analytics in isolation: it is the pre-joined exposure-to-adoption answer delivered in hours instead of weeks (established across prior modules as the one unmet job and sole Cornered Resource). Quantified value, indicative based on public information:
- Eliminated DIY glue: a data team maintaining warehouse joins (dbt/Snowflake) between flag exposure and product events typically burns 0.5–1.5 FTE plus warehouse compute. At a loaded est $180K/FTE, that is est $90–270K/year removed per mid-market account.
- Subscription consolidation: collapsing 2–4 overlapping contracts (LaunchDarkly + Amplitude/Pendo + experimentation) at est $40–200K each yields buyer-visible savings and is the wedge.
- Decision velocity: cycle-time-to-evidence from weeks to hours reduces feature-waste spend; harder to quantify, treat as soft ROI, not the primary sell.
The defensible value is the deleted glue plus consolidation, not vague "faster decisions."

**Cost to Serve** (indicative; private-company costs require validation)
For B2B/Digital SaaS, the dominant cost elements:
- Edge-delivery infrastructure (LaunchDarkly flag evaluation): high-availability, low-latency, multi-region. This is the structurally heaviest cost and the one that constrains a usage-priced floor. Assumption: this runs materially above pure-analytics COGS.
- Event ingestion and storage (Pendo analytics + merged event stream): scales with monthly tracked events/MAU; warehouse and pipeline compute.
- Support and onboarding/integration: elevated during the SDK-merge era because integration depth is the value; design-partner motion is high-touch.
- Third-party: cloud (AWS/GCP), data warehouse egress, compliance/audit tooling (SOC 2).
Blended gross margin assumption: 70–78%, below best-in-class pure SaaS (80%+) because edge delivery carries real infrastructure cost. What would change the estimate: actual LaunchDarkly COGS split (flag-eval compute vs storage), event-volume distribution per account, and how much support is permanently elevated vs transitional. Flag all four as unvalidated.

**Pricing Mechanic Design**
Recommended: a platform tier priced on a connected-application + tracked-MAU base, with the joined exposure-to-adoption capability as the tier gate, not a per-seat line. Rationale against the four tests:
- Predictable: customers forecast MAU and app count, not flag-evaluation volume (which spikes unpredictably and punishes the behavior we want, more releases).
- Value-aligned, not seat-aligned: revenue grows with the customer's user base and shipping surface, the thing that generates the proprietary dataset.
- Scales with success: more apps instrumented and more MAU measured means more value captured, and the longitudinal dataset compounds (Jevons effect from Value Stack).
- Defensible vs DIY: price the platform fee below the loaded cost of maintaining warehouse joins (est $90–270K), so build-it-yourself is uneconomic for the target mid-market segment, while keeping flag primitives off a per-flag meter where OSS and Statsig set the price floor near zero.
Avoid usage-on-flag-evaluations as the headline meter: it invites Statsig/AWS AppConfig price comparison on a commoditizing layer.

**Pricing Comparison**
Competitive benchmarks (public/list pricing, treat as directional):
- Statsig (OpenAI-backed): aggressive free tier, usage/event pricing; sets the floor on flags+experimentation. Cannot be beaten on price; do not try.
- LaunchDarkly standalone: hybrid seat + MAU/connection, enterprise deals est $50–150K.
- Amplitude: event/MAU-based, enterprise est $40–120K, NRR softening near 100%.
- OSS (Unleash, Flagsmith, GrowthBook): near-zero license, no joined loop.
Positioning: premium on the joined platform, parity-to-discount on the bundle. The combined platform should price 10–20% above the sum a buyer would rationally pay for the two best-of-breed point tools only where the joined dataset is real; simultaneously present a consolidation discount versus their current 2–4 invoices so procurement sees net savings. This is premium-per-unit-value, penetration-per-total-invoice. It is only defensible if the merged SDK exists (the load-bearing risk across every prior module).

**Scenario Analysis** (Year 1 incremental ARR, indicative)
Assumed combined platform ACV per account by scenario, applied to 10/25/50 net-new/consolidated logos:

| Scenario | Assumed ACV | 10 customers | 25 | 50 |
|---|---|---|---|---|
| Conservative (price-sensitive, Statsig pressure) | est $80K | est $0.8M | est $2.0M | est $4.0M |
| Base (competitive bundle, modest premium) | est $150K | est $1.5M | est $3.75M | est $7.5M |
| Optimistic (premium, joined dataset proven) | est $250K | est $2.5M | est $6.25M | est $12.5M |

These are incremental platform-uplift figures, not total contract value, and sit inside the est $150–300M incremental-ARR thesis (Market Sizing). The swing factor between Conservative and Optimistic is entirely whether the merged SDK and pre-joined dataset are real, justifying premium ACV. If shallow, default to Conservative.

**Migration Path**
Pendo today is seat-based; LaunchDarkly is hybrid seat + MAU/connection. To avoid a revenue cliff:
- Grandfather existing seat contracts; introduce the platform tier only at renewal (the consolidation trigger already identified as the wedge).
- Price-neutral floor: set each migrating customer's first platform-year at no less than their current combined spend across the tools being consolidated, so the transition is never a discount event; capture upside through MAU/app expansion thereafter.
- Use a "consolidation credit" rather than a discount: bundle the eliminated DIY/glue cost as the savings story so the saving lands in the customer's internal budget, not Pendo's ARR.
- Dual-run the meters for one cycle to validate MAU-based ACV against historical seat revenue before full cutover. Net Revenue Retention is protected if the new base meters land at or above prior seat spend.

**Questions to Improve This Analysis**
1. What is LaunchDarkly's actual COGS split (edge flag-evaluation compute vs event storage), and what gross-margin floor does edge delivery impose on any usage price?
2. What is the event-volume and MAU distribution across the target mid-market book, so MAU-based pricing can be calibrated against current seat revenue?
3. What do customers currently spend, in FTE and compute, maintaining DIY exposure-to-adoption joins (validates the DIY-displacement price ceiling)?
4. In recent Statsig win/loss, what premium (if any) did buyers pay for a joined dataset versus Statsig's usage price?
5. What is current combined per-account spend across the 2–4 tools being consolidated, so the price-neutral migration floor can be set per segment?
6. How much of elevated support/onboarding cost is permanent versus transitional to the SDK-merge period?
7. What signed willingness-to-pay evidence (paid pilots, LOIs) exists for the platform tier, versus stated intent (treat all stated WTP as attitudinal per the Discovery plan)?

Sources
- [Pendo pricing](https://www.pendo.io/pricing/) - seat/MAU structure context for migration section.
- [LaunchDarkly pricing](https://launchdarkly.com/pricing/) - hybrid seat + MAU/connection benchmark.
- [Statsig pricing](https://statsig.com/pricing) - usage/free-tier floor on flags+experimentation.
- [Amplitude pricing](https://amplitude.com/pricing) - event/MAU benchmark and NRR context.
- Sean O'Neill, [Build vs Buy](https://www.linkedin.com/pulse/build-vs-buy-make-beer-taste-better-sean-o-neill/) - DIY-displacement price ceiling framing.
- Sean O'Neill, [When Code Gets Cheap](https://www.linkedin.com/pulse/when-code-gets-cheap-what-comes-after-sean-o-neill-kfsve/) - pricing on joined outcome vs commoditizing flag layer.
The Value Stack is a layered view of where value is created and captured in the technology ecosystem serving Pendo's ICP (mid-market-to-enterprise software producers), from cloud infrastructure at the base to the enterprise buyer at the top.

**PART A - Value Stack Position**

**Today's value chain (before the merged platform is at scale).** The enterprise software producer (Pendo's ICP) pays est $40–200K per tool per year and receives faster, safer releases and adoption evidence. Below them: internal platform-engineering teams build DIY glue (warehouse joins in Snowflake, dbt models) to link flag exposure to adoption. Point vendors capture the wallets: LaunchDarkly (feature management, est $100M+ ARR), Amplitude/Pendo (product analytics, $8–10B segment), Statsig (the fused-stack insurgent, OpenAI-backed). Underneath sit foundation models and cloud infrastructure (AWS/GCP), which capture rising, durable margin.

The combined Pendo + LaunchDarkly entity aims to serve product and engineering leaders jointly, displace the DIY glue layer and the multi-vendor renewal stack, and create one new layer: a pre-joined, longitudinal exposure-to-adoption data layer that point tools and warehouse joins cannot replicate at release speed.

Summary sentence above the table: this maps where the proposition sits in the ICP's digital value stack.

| Value Stack Layer | Pendo's Role | Current Value Capture | 24-Month Outlook |
|---|---|---|---|
| End Customer (software producer) | Buyer; consolidates 2–4 subs into one | Pays est $40–200K/tool/yr; gets release-to-adoption evidence | Holds (gains negotiating power) |
| Internal IT / DIY glue | Displaces (deletes warehouse join) | Eng time on dbt/Snowflake joins | Loser (target to eliminate) |
| System of Context (unified data layer) | Creates; the moat asset | None yet; build challenge | Winner if SDK genuinely merges |
| Focused Apps (analytics, feature mgmt) | Core today, pre-merger | $8–10B analytics; est $100M+ LD ARR | Holds, with pricing pressure |
| Commodity flag/experiment SaaS | Competes (Statsig, OSS) | Compressing toward free | Loser (price collapse) |
| Foundation Models / Cloud | Consumes | Rising, durable | Winner |

**Where Pendo sits today:** a cluster of **Focused Applications** (product analytics core, plus in-app guidance, feedback). The acquisition thesis is to convert this into a **System of Context** play, the unified data layer joining release events to adoption. It is not a System of Record (it does not own the source of truth for code or identity), and not yet a Vertical SaaS with a structural moat. The re-rate from point-tool multiple to platform multiple depends entirely on building the context layer.

**PART B - Cost Curve Impact**

The Code Cost Curve is the observed trend of the cost to produce equivalent code output halving roughly every 12 months, driven by GenAI coding tools ([When Code Gets Cheap: What Comes After SaaS?](https://www.linkedin.com/pulse/when-code-gets-cheap-what-comes-after-saas-sean-o-neill-kfsve/)).

**1. What gets cheaper to replicate.** Feature-flag primitives, SDK plumbing, rollout/targeting logic, basic event capture, and dashboard UIs. These are the layers OSS (Unleash, Flagsmith, GrowthBook) and Statsig already commoditize; cheap code accelerates the slide toward free. A motivated platform team can now stand up flags-plus-events DIY faster than before, strengthening the build-not-buy option for the engineering wallet.

**2. What gets MORE valuable.** The proprietary, longitudinal, pre-joined exposure-to-adoption dataset (cannot be back-filled by anyone who did not instrument it earlier); edge-delivery reliability and instant rollback at enterprise scale; cross-client benchmarks; enterprise audit/governance trails; and decade-old workflow integrations. Cheap code lowers the cost of features, not the cost of accumulated data and trust.

**3. Timeline pressure.** Pricing pressure on the flag/experiment layer is real within **12 months** (Statsig, OSS). The current proposition becomes materially weaker by **24 months** if the merged SDK and pre-joined data layer are not shipped, because by then the only defensible asset (the joined dataset) will not have accumulated history, and the offer collapses to cross-sell of two commoditizing point tools. Must-have by month 24: merged SDK as default release path, exposure-cohort view, preserved rollback fidelity, and a meaningful longitudinal data corpus.

**PART C - Winners and Losers (1-3 Years)**

**Winners:** owners of proprietary, hard-to-replicate data and trust layers (a successfully merged Pendo+LaunchDarkly context layer); cloud and foundation-model providers; insurgents with structural cost/distribution advantage (Statsig via OpenAI) on the commoditizing layers.

**Losers:** standalone flag vendors and experimentation point tools (price collapse); pure-analytics players with softening retention (Amplitude, NRR near 100%); and DIY glue labor. **Labor impact:** platform/data engineers who hand-build and maintain warehouse joins face reduced demand for that specific work as the join becomes a product feature; near-term displacement of glue-maintenance hours is honest to acknowledge, even as cheaper instrumentation may expand total experimentation demand later.

**Where Pendo sits today:** straddling the line. Its Focused-App layers are on the losing side; its potential context layer is on the winning side. To land on the winning side it must ship the merged SDK and accumulate proprietary joined data before competitors or cheap-code DIY close the window.

**PART D - Jevons Paradox**

The Jevons Paradox holds that as efficiency of resource use rises, total consumption of that resource tends to increase rather than fall ([Jevons paradox](https://en.wikipedia.org/wiki/Jevons_paradox)).

As code (and therefore releasing and experimenting) gets cheaper, teams will ship and test far more often, expanding total demand for release control and adoption measurement. The question is who captures that surplus. On the spectrum from **surplus capture** (essential, hard-to-substitute, pricing power holds) to **commodity pressure** (interchangeable, pricing collapses despite rising volume), Pendo's flag/experiment layers sit toward commodity pressure (Statsig and OSS make them substitutable). The unified context layer sits toward surplus capture: more releases generate more exposure events, deepening a dataset only Pendo holds, and that data compounds in value with volume.

**To shift toward surplus capture:** make the merged SDK the default instrumentation path (so every new release feeds the proprietary corpus), price on the joined outcome rather than seats or flag volume, and lock in enterprise governance/audit that DIY and free tiers cannot match. Without these, rising release volume flows as surplus to Statsig, cloud, and the buyer, not to Pendo.

Sources
- [When Code Gets Cheap: What Comes After SaaS? (Sean O'Neill)](https://www.linkedin.com/pulse/when-code-gets-cheap-what-comes-after-saas-sean-o-neill-kfsve/) - Value Stack framework, Code Cost Curve, moat disruption.
- [Build vs Buy (Sean O'Neill)](https://www.linkedin.com/pulse/build-vs-buy-make-beer-taste-better-sean-o-neill/) - DIY-glue threat assessment.
- [Jevons paradox (Wikipedia)](https://en.wikipedia.org/wiki/Jevons_paradox) - definition for Part D.
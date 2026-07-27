The Value Stack is a layered view of where value is created and captured in the technology ecosystem serving Pendo's ICP, from cloud infrastructure at the base to the enterprise buyer at the top.

**Part A - Value Stack Position**

Today, before this deal is at scale, the release-and-measure value chain for an enterprise software org runs roughly as follows. The End Customer (a 1,000+ employee SaaS or digital-product org) pays est $150K–$500K annually across this stack and receives faster, safer releases plus evidence of what shipped well. Below them: Systems Integrators and internal platform teams wire tools together (services spend, low product moat). Feature-management vendors (LaunchDarkly, Split/Harness, Statsig) capture est $1.5–2B globally for release control. Product-analytics vendors (Pendo, Amplitude, Mixpanel) capture est $8–12B for measurement. Underneath sit horizontal platforms (OpenFeature, warehouses), foundation models, and cloud (AWS/Azure/GCP), which capture the largest and most durable pools. Pendo+LaunchDarkly aims to displace the SI/glue layer and the "two-tool reconciliation" tax, creating a new layer: the unified release-to-outcome data graph.

| Value Stack Layer | Pendo's Role | Current Value Capture | 24-Month Outlook |
|---|---|---|---|
| End Customer (enterprise buyer) | Serves CPO + CTO jointly | est $150K–$500K/yr per account | Holds (demand rises) |
| Internal IT / DIY flag builds | Competes against | Near-zero marginal (OpenFeature) | Loser to commodity flags |
| SIs / Pro services | Displaces glue work | Services margin | Loser (automation erodes) |
| System of Context (release-to-outcome graph) | Aspires to own | est 0 today (not built) | Winner if fused |
| Focused / vertical SaaS | Competes (Statsig, Amplitude) | Share of est $10B+ | Holds, price pressure |
| Commodity app SaaS (flags, dashboards) | Partly here today | Eroding | Loser |
| Horizontal platforms / FM / Cloud | Buys from | Largest, durable pools | Winner (surplus capture) |

Where Pendo sits today: a Focused Application play (best-of-breed product analytics) bolted to another Focused Application (LaunchDarkly's feature management). It is not yet a System of Record. The entire investment thesis is the migration from two Focused Applications to one System of Context: the governed graph linking a release decision to its downstream adoption and revenue. Absent that fusion, the combined entity remains two commodity-pressured applications under one invoice.

**Part B - Code Cost Curve Impact**

The Code Cost Curve is the observed trend of the cost to produce equivalent code output halving roughly every 12 months, driven by GenAI coding tools (see [When Code Gets Cheap: What Comes After SaaS?](https://www.linkedin.com/pulse/when-code-gets-cheap-what-comes-after-saas-sean-o-neill-kfsve/)).

What gets cheaper to replicate: the flag-evaluation primitive (already near-free via OpenFeature/AppConfig), a basic toggle UI, standard dashboards, SDK scaffolding, and simple A/B test harnesses. A mid-market team with Copilot/Cursor can now build "good enough" internal flags in weeks. Cheaper code also lets Statsig and Amplitude ship converged bundles faster, intensifying price competition, not DIY substitution.

What gets MORE valuable: the proprietary, accumulating release-to-outcome dataset (every governed release joined to adoption and revenue), the globally distributed sub-millisecond flag-delivery edge, multi-language SDK breadth at enterprise SLA, audit/compliance/governance surfaces regulated buyers require, and cross-client benchmarks ("features shipped under governance lift adoption X%"). These deepen with usage and resist replication regardless of code cost.

Timeline pressure: the current proposition weakens materially at the 12-month mark on price (rival convergence bundling), and at 24 months on differentiation if the unified graph is not shipped. By month 24 the fused identity/event join, a defensible flag-to-revenue number on real customer data, and a governed agent API for programmatic flag changes must be in place. Ship only a co-sold bundle past that window and the deal is undifferentiated premium-priced fast-follower exposed to commodity pricing.

**Part C - Winners and Losers (1-3 Year Horizon)**

Winners: cloud infrastructure and foundation-model providers (surplus capture, essential and hard to substitute); vendors owning proprietary outcome data and enterprise-grade governance; compliance-heavy release platforms serving regulated buyers who are price-insensitive. Losers: standalone flag vendors and pure dashboard tools whose primitive is commoditizing; SIs and internal glue teams whose integration labor is automated away; any "two tools, one invoice" bundle priced at a premium without a fused data model.

Labor displacement (near-term, honest): release/instrumentation engineers and integration consultants whose core work is wiring flags-to-analytics face real pressure on hours and headcount as the join becomes a product feature and agents scaffold deploys. Jevons dynamics (cheaper safe-release expands total release volume) may reabsorb some of this over 3+ years, but near-term wage and hours pressure on that pool is the realistic outcome.

Where Pendo sits and what must change: today on the losing side (two commodity-pressured applications). To move to the winning side it must convert the proprietary release-to-outcome graph into a System of Context that competitors cannot cheaply rebuild, and prove a hard ROI number a CFO will underwrite.

**Part D - Jevons Paradox Assessment**

The Jevons Paradox holds that as efficiency in using a resource rises, total consumption of that resource tends to increase rather than fall (see [Jevons paradox on Wikipedia](https://en.wikipedia.org/wiki/Jevons_paradox)). On the spectrum from surplus capture (demand rises and pricing power holds because the product is essential and hard to substitute) to commodity pressure (demand rises but pricing collapses because the product is interchangeable), Pendo+LaunchDarkly today sits closer to the commodity-pressure end: cheaper code expands the volume of releases and experiments, but the flag primitive and dashboards are increasingly interchangeable, so the surplus flows down the stack to cloud and model providers, not to Pendo.

To shift toward surplus capture, the company must make itself the essential, hard-to-substitute layer: own the queryable release-to-outcome graph as the system of record for software ROI, accumulate cross-client benchmark data that improves with scale, and lock in regulated buyers with audited governance they cannot self-build. That converts rising release volume into a compounding data moat rather than a price war.

Sources
- [When Code Gets Cheap: What Comes After SaaS?](https://www.linkedin.com/pulse/when-code-gets-cheap-what-comes-after-saas-sean-o-neill-kfsve/) - Code Cost Curve, Value Stack layers, and data-graph moat framing.
- [Jevons paradox (Wikipedia)](https://en.wikipedia.org/wiki/Jevons_paradox) - efficiency-drives-consumption principle and the surplus-capture vs commodity-pressure spectrum.
- [OpenFeature](https://openfeature.dev) - evidence of flag-primitive commoditization.
- Prior modules (Competitive Landscape, JTBD, ICP, Gap Analysis) in this package - release-to-outcome graph as the load-bearing moat, cross-buyer risk, and regulated-enterprise beachhead.
The Value Stack is a layered view of where value is created and captured in the technology ecosystem serving Pendo's ICP (digitally mature software producers), from cloud infrastructure at the base to the enterprise buyer at the top.

**Part A - Value Stack Position**

Today, before the combined platform is at scale, the chain runs: the **End Customer** (a 500+ employee software producer) pays est $130K-$450K/year across product analytics, adoption, and feature management, and receives faster, safer releases plus the ability to see what features do. Below them, **Internal IT/DIY** teams stitch LaunchDarkly flag exposures to Pendo or Amplitude events by hand (zero license capture, real labor cost). **Point vendors** (Amplitude est $300M ARR; LaunchDarkly, Pendo est $200M+ each; Statsig, Split/Harness, Optimizely) capture category budgets. **Horizontal platforms and foundation models** (the LLM coding tools) and **cloud infrastructure** (AWS, GCP) sit beneath, capturing the compute. Pendo-with-LaunchDarkly aims to displace the DIY stitching layer and the unjoined point-tool boundary, creating one new layer: the joined flag-to-outcome data graph.

The Value Stack is the layered view of where value is created and captured in the ecosystem serving Pendo's ICP.

| Value Stack Layer | Pendo's Role | Current Value Capture | 24-Month Outlook |
|---|---|---|---|
| End Customer (software producer) | Buyer; consolidation target | est $130K-$450K/yr spend, fragmented | Holds (pays less per outcome) |
| Internal IT / DIY stitching | Displaces this labor | $0 license, high hidden labor | Loser (Pendo absorbs) |
| Focused Apps (Statsig, AI-native) | Direct seam rival | est $50K-$300K deals | Winner (fast, well-capitalized) |
| System of Context (joined data graph) | New layer Pendo creates | Nascent, unowned | Winner if unified |
| Commodity flag/analytics SaaS | Cedes low end | Price-pressured | Loser |
| Foundation models / cloud | Consumes, does not own | Captures compute surplus | Winner |

Pendo today is a **Focused Application** play (product analytics plus adoption). The acquisition's bet is to graduate into a **System of Context**: not the system of record for the app itself, but the authoritative join between what shipped (flags) and what it produced (adoption/outcomes). That is the precise and defensible claim; "system of record for software change" is aspirational until the unified data graph ships.

**Part B - Cost Curve Impact**

The Code Cost Curve is the observed trend of the cost to produce equivalent code output halving roughly every 12 months, driven by GenAI coding tools ([When Code Gets Cheap: What Comes After SaaS?](https://www.linkedin.com/pulse/when-code-gets-cheap-what-comes-after-saas-sean-o-neill-kfsve/)).

1. **What gets cheaper to replicate:** SDK plumbing, flag-toggling logic, basic A/B readouts, in-app guide rendering, and event capture. A competent team with AI tooling can now build standalone flagging or a thin analytics dashboard in weeks. This is exactly the low end Pendo's positioning deliberately cedes (PostHog, GrowthBook, AWS AppConfig). Pricing pressure here is fast, within 12 months.

2. **What gets MORE valuable:** The assets that code cannot conjure: the **proprietary joined data graph** (flag exposure natively linked to longitudinal adoption and retention), **cross-customer experiment benchmarks**, **progressive-delivery reliability at enterprise scale**, embedded **governance and audit trails**, and the **switching cost** of two installed enterprise bases. These are organizational and data moats, not code moats, so they survive the curve.

3. **Timeline pressure:** Standalone components face material erosion at **12-18 months**. The combined proposition stays defensible **24-36 months** only if the unified data graph (single API, shared event schema, Terraform provider) is in place; if the integration remains two APIs bolted together, AI-built point tools commoditize the parts before the moat forms. The non-negotiable capability by month 18: native flag-to-outcome join on shared identity.

**Part C - Winners and Losers (1-3 Year Horizon)**

**Winners:** Owners of proprietary cross-customer data and trusted systems of context (the combined Pendo platform, if integrated); foundation-model and cloud layers capturing compute; AI-native unified players (Statsig) that move fast. **Losers:** Pure-play flag utilities and entry analytics whose capability is now AI-replicable; DIY integration labor (the engineers who hand-stitch flags to events face displacement of those hours as the join is productized); commodity adoption overlays. Pendo sits **mid-spectrum today**: its standalone analytics is replicable, but the joined data graph is not. To land on the winning side it must (a) prove shared-account penetration so one buyer funds the platform, and (b) ship the unified graph, not glue.

**Part D - Jevons Paradox Assessment**

The Jevons Paradox holds that as technological progress makes a resource more efficient to use, total consumption of that resource tends to rise rather than fall ([Jevons paradox](https://en.wikipedia.org/wiki/Jevons_paradox)). As building software gets cheaper, total software shipped explodes, so the volume of releases, experiments, and features that need measuring and governing grows sharply.

On the spectrum from surplus capture (essential, hard to substitute, pricing power holds) to commodity pressure (interchangeable, pricing collapses), Pendo's standalone flagging and basic analytics sit toward **commodity pressure**: more code shipped, but the tooling is substitutable, so price falls even as demand rises. The joined data-graph layer sits toward **surplus capture**: when ten times more features ship, "did this change create value, and is it safe and auditable?" becomes more essential and harder to substitute, because only the platform holding the native join can answer it across the org. To shift decisively toward surplus capture, Pendo must own the join as the single trusted source (one schema, one API), accumulate cross-customer benchmarks no rival can replicate, and become the governance and audit control plane for software change, including AI-generated features. Without that, rising release volume flows as surplus to the cheap-to-build point tools and the compute layers beneath, not to Pendo.

Sources:
- [When Code Gets Cheap: What Comes After SaaS? (Sean O'Neill)](https://www.linkedin.com/pulse/when-code-gets-cheap-what-comes-after-saas-sean-o-neill-kfsve/) - Value Stack framework, Code Cost Curve, data-moat-over-code-moat basis.
- [Jevons paradox (Wikipedia)](https://en.wikipedia.org/wiki/Jevons_paradox) - efficiency-drives-consumption definition for Part D.
- [Helmer's 7 Powers](https://7powers.com) - switching-cost and data-moat durability behind the surplus-capture argument.
- Prior modules (Competitive Landscape, Gap Analysis, JTBD) - moat inventory, unified-data-graph constraint, buyer-convergence gate.
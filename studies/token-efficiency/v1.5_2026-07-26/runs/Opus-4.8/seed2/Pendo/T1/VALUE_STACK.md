**Part A - Value Stack Position**

The Value Stack is a layered view of where value is created and captured in the technology ecosystem serving Pendo's ICP (software-producing companies, 200-5,000 employees, running continuous delivery).

Today, before the combined entity is at scale, the value chain for this market looks like this: The **End Customer** (the software vendor) pays est $40-400K/year across release and product tooling and receives faster, safer releases plus evidence of feature adoption to justify R&D. Beneath them, **Internal Eng/DIY** stitches OSS flags (Unleash, Flagsmith) to homegrown dashboards; **SIs/Pro Services** rarely touch this category (self-serve, developer-led); **Focused Apps** (Statsig, LaunchDarkly, Pendo, Amplitude) capture the bulk of category spend; **Horizontal Platforms** (Segment/CDP, Snowflake, cloud config) sit below; **Foundation Models** (OpenAI, Anthropic) and **Cloud Infra** (AWS, Azure) form the base. Pendo + LaunchDarkly aims to create a new layer above the point tools: a **System of Context** that joins release events to adoption outcomes, displacing the manual Eng-Product stitch that Internal Eng performs today.

| Value Stack Layer | Pendo+LD Role | Current Value Capture | 24-Month Outlook |
|---|---|---|---|
| End Customer (software vendor) | Buyer; gains release-to-adoption proof | Pays est $40-400K/yr per account | Holds; demand rises |
| Internal Eng / DIY join | Displaced target | Hidden cost: up to 3 days/sprint | Loser; automated away |
| Focused Apps (flags, analytics) | Pendo+LD competes here | Feature mgmt est $1.5-2B; product experience est $5-7B | Mixed; flags lose, join wins |
| System of Context (release-to-adoption) | New layer Pendo+LD creates | est $0 today (does not exist) | Winner if data moat holds |
| Horizontal Platforms (CDP, warehouse) | Substrate / partial substitute | Large, growing | Holds; could absorb the join |
| Foundation Models / Cloud | Cost base | Surplus-capture layer | Winner |

Pendo + LaunchDarkly sits today as two **Focused Application** plays. The acquisition thesis is to graduate the combination into a **System of Context** (not a System of Record: it observes and joins behavior, it does not own the source-of-truth transaction). This distinction is load-bearing: System of Context value rests entirely on the proprietary joined dataset, the central unverified bet.

**Part B - Cost Curve Impact on This Proposition**

The Code Cost Curve is the observed trend of the cost to produce equivalent code output halving roughly every 12 months, driven by GenAI coding tools ([When Code Gets Cheap: What Comes After SaaS?](https://www.linkedin.com/pulse/when-code-gets-cheap-what-comes-after-saas-sean-o-neill-kfsve/)).

**What gets cheaper:** Flag CRUD, simple percentage-based targeting, single-app event dashboards, and basic guided-onboarding overlays. These are the commodity surfaces of both products. An AI-assisted platform team can stand up an internal flag service plus a Snowflake-backed adoption query in days, not quarters. This directly pressures LaunchDarkly's flag pricing within 12 months (consistent with the Competitive Landscape finding) and erodes Pendo's low-end analytics differentiation.

**What gets MORE valuable:** The cross-domain joined dataset (which release reached which user, producing what adoption and feedback), multi-language low-latency SDK fleet reliability at enterprise scale, cross-customer adoption benchmarks, and SOC2/audit-grade governance. Cheap code makes any single feature replicable; it does not hand a competitor the proprietary identity-resolution graph spanning deploy and behavior across thousands of customers. Code commoditizes; data and trust do not.

**Timeline pressure:** Materially weaker at **24 months** if no additional moat ships. The commodity floor (flags, basic dashboards) erodes within 12 months; the protected core (the join) only becomes a moat once the unified data model and cross-domain identity resolution are live and accumulating proprietary data. The required capabilities by month 12-18: a shipped release-to-adoption join surfaced to both buyers, plus measured cross-sell attach clearing 15-20%. Miss that, and the combination is two depreciating point tools.

**Part C - Winners and Losers (1-3 Year Horizon)**

**Winners:** Owners of proprietary, hard-to-replicate datasets and trusted governance. If Pendo + LaunchDarkly ships the join, it sits here. Statsig (price-aggressive, spans scope) gains share at the commodity layer. Cloud and foundation-model providers capture surplus regardless.

**Losers:** Standalone flag-CRUD vendors and OSS-pressured pricing (LaunchDarkly's commodity revenue specifically). Pure single-app analytics dashboards. The **internal platform-engineering hours** currently spent hand-stitching release-to-adoption data: this labor is the displacement target, and near-term that means fewer such roles or reallocated headcount, honestly acknowledged even if Jevons dynamics later expand total demand.

**Where Pendo+LD sits today:** On the fence. As two Focused Apps it is exposed to the commodity erosion. To land on the winning side it must convert into a System of Context whose value is the joined dataset, priced on that dataset, not on flag seats or MAU bundles.

**Part D - Jevons Paradox Assessment**

The Jevons Paradox holds that as efficiency in using a resource rises, total consumption of that resource tends to increase rather than fall ([Jevons paradox](https://en.wikipedia.org/wiki/Jevons_paradox)).

As code gets cheaper, software vendors ship far more features, far faster. Total demand for release control and adoption insight rises. But rising demand does not guarantee captured surplus. On the spectrum from surplus capture (essential, hard to substitute, pricing power holds) to commodity pressure (interchangeable, pricing collapses), Pendo + LaunchDarkly sits in the **middle, drifting toward commodity** if it ships only flags and dashboards. More features shipped means more flag operations, but flags are increasingly interchangeable (OSS, cloud-native), so that volume flows through at collapsing prices.

The lever to shift toward surplus capture is the **joined dataset and the trust layer around it**. When every shipped feature must be answered with "did it get adopted, by whom, with what feedback," and only Pendo + LaunchDarkly can answer that across a governed cross-customer benchmark, demand growth converts into pricing power. The resource that becomes essential is not code or flags; it is the proprietary release-to-adoption evidence. Owning that, plus audit-grade governance, is what moves this proposition from airline-style price-taking toward foundry-style surplus capture. Without it, Jevons growth accrues to the cloud and model layers below, not to Pendo.

**Sources**
- [When Code Gets Cheap: What Comes After SaaS?](https://www.linkedin.com/pulse/when-code-gets-cheap-what-comes-after-saas-sean-o-neill-kfsve/) - Value Stack framework, Code Cost Curve, data-moat-vs-code defensibility (Parts A, B, C).
- [Hidden Cost of Unusable B2B Software](https://www.linkedin.com/pulse/hidden-cost-unusable-b2b-software-sean-o-neill-mpiue/) - hidden internal-coordination cost framing (Part B, DIY join).
- [Jevons paradox (Wikipedia)](https://en.wikipedia.org/wiki/Jevons_paradox) - efficiency-consumption dynamic (Part D).
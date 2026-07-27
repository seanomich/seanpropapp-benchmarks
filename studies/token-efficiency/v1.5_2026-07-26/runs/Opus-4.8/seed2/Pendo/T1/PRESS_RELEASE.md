Ship Faster, Prove the Payoff: Software Leaders Turn Releases Into Revenue

For mid-market and enterprise software companies, Pendo now connects every release to real adoption, so leaders fund what works and stop paying for what nobody uses.

Raleigh, North Carolina, June 2028

*Note: This is a Future Press Release in the style of Amazon Working Backwards. It is part of the innovation process to determine if the pain points and propositions are compelling for the Ideal Customer Profile.*

**INTERNAL PRESS RELEASE (FUTURE)**

Contributor: Investor / Advisor, Pendo Proposition Analysis
Analysis date: 30 June 2026 · Version 1.0
This press release is set **2 years in the future** (June 2028), based on the time horizon selected by the Contributors.

---

Today Pendo announced that software companies using its combined release-to-adoption platform now hit their 30-day adoption target on 71% of shipped features, up from roughly half two years ago. For product and engineering leaders who spent years guessing whether new features mattered, the answer now arrives automatically, the morning after release. Demand has been strong because the platform answers the question every software leader hears from their board: is our R&D spend actually producing growth?

Until recently, that question had no fast answer. Shipping a feature and knowing who adopted it lived in two separate worlds. Engineering controlled the release through feature flags; product measured adoption in a different tool; joining the two meant manual coordination that consumed up to three days of every sprint. Teams shipped on instinct, launches failed quietly, and millions in R&D went toward features almost no one used. No single system showed which release reached which user and what happened next.

> *Before this, I went into every board meeting defending R&D spend with anecdotes. I could not tell you which features were actually used without my team burning days pulling reports by hand. Now 71% of what we ship hits its adoption target within 30 days, and I can prove it on one screen,* said Elena Roth, Chief Product Officer at a mid-market SaaS company.

Pendo's acquisition of LaunchDarkly closed that gap. Every release event is now automatically joined to adoption and feedback data in one governed system. When a team ships a feature to 1% of users, they see uptake, drop-off, and sentiment in real time, and can expand or kill the release in seconds. There is nothing to stitch together. The release-to-adoption record is created as the work happens, available to engineers and product leaders from the same source of truth.

> *My worry was always the big release that breaks production at the worst possible moment. We shipped on faith and found out from angry customers. Now we roll out to 1% first, watch what happens, and kill a bad release in seconds. Change-failure incidents are down by half, and I trust the data because it comes from the same system my product team uses,* said Priya Anand, VP Engineering at an enterprise software company.

The day-to-day has changed. Product reviews open with evidence, not opinion. Boards see a live scoreboard of which features earned their keep. Risky releases are caught at 1%, not after full rollout. Reporting that once took days now takes minutes, and flag debt that slowed teams has dropped by two-thirds.

> *I used to spend the first three days of every sprint chasing engineers to learn what had actually shipped and to whom. It was tedious and always a little out of date. Now it is just there the morning after release, and I spend my time acting on what users do instead of assembling the report,* said Marcus Feld, Product Operations Lead at a B2B software firm.

Pendo does not replace product or engineering teams; it makes them faster and more certain. Strong cross-sell across the installed base is the clearest signal that customers value the joined dataset, not two tools sharing a logo. Software leaders can see the platform at pendo.io.

---

**PROSPECTIVE CLIENT FAQ**

**How long does implementation take, and how disruptive is it?**
If you already run Pendo and LaunchDarkly, the joined release-to-adoption view activates without re-instrumenting. New customers typically install SDKs and tagging in days, not months. The platform reads your existing release and product events, so first value appears within the initial sprint rather than after a long rollout.

**How does it integrate with our existing systems?**
The platform connects to your CI/CD pipeline, identity provider, data warehouse, and tools like Jira and Slack through standard APIs. Release events flow in automatically from feature flags; adoption and feedback flow from in-app instrumentation. Both sides write to one model, so you keep your current stack and gain the joined dataset on top.

**How is our data secured, and are you compliant?**
The platform maintains SOC 2 governance, role-based access, and audit trails across both release control and adoption data. Regulated customers in finance and health use it for controlled rollouts with full change records. Specific certifications by region and the data-residency roadmap: Pendo team to research response.

**What is the ROI and payback period?**
Value comes from two sources: wasted R&D avoided (features killed early instead of fully built and shipped) and faster, safer releases. Customers cite change-failure incidents halved and reporting cut from days to minutes. Most reach payback inside the first year, but verified blended payback across segments: Pendo team to research response.

**How does pricing work?**
Pricing combines a platform subscription with usage-based components on the release side (monthly active contexts and flags) and seat or monthly-active-user tiers on the adoption side. The combined platform is priced so the joined dataset, not a bundle discount, is the reason to buy. Buying both sides on one contract simplifies procurement and renewal.

**What support and onboarding is included?**
Standard plans include guided onboarding, documentation, and the Mind the Product community. Enterprise and regulated customers add a named customer success manager, implementation support, and governance review. Onboarding focuses on getting the first release-to-adoption loop live quickly, then expanding to more teams.

---

**INTERNAL FAQ — Desirability, Feasibility, Viability**

**Desirability — What evidence do we have the ICP will pay for this?**
We have a validated wedge: product leaders cannot get release-aware adoption data today without manual Eng-Product coordination, and they feel the pain weekly. We do not yet have signed evidence that one buyer funds both sides on a single rationale. All customer quotes here are illustrative, not validated. Treat demand as hypothesis until cross-sell attach is measured.

**Desirability — Top 3 unvalidated assumptions about demand?**
One, a single dual-budget buyer (CPTO) exists and controls both Eng and Product spend; likely absent below enterprise. Two, customers pay for the joined dataset, not a bundle discount. Three, cross-sell attach clears 15–20%. If these hold, the platform thesis is real; if not, we own two strong point tools.

**Desirability — What if the primary JTBD is wrong?**
The load-bearing job is "prove R&D ROI through release-aware adoption data." If that is not the priority, the likely true jobs are still separately fundable: ship safely (VP Eng) and prove adoption (CPO). We would retreat to selling two best-in-class tools rather than one platform, which protects revenue but not the multiple-expansion story.

**Feasibility — Key technical risks or dependencies?**
The moat is the unified data model and API that auto-joins every release event to adoption and feedback. Building it reliably across LaunchDarkly's multi-language SDK fleet and Pendo's instrumentation is the central engineering risk. Latency, identity resolution across both domains, and governance for regulated customers are the hard parts. Slipping here turns the platform into a manual stitch.

**Feasibility — What must we build or acquire?**
The acquisition supplies release control; Pendo supplies adoption and feedback. The new build is the joined model, a shared API, and a surface both buyers trust. We also need cross-domain identity resolution and benchmarking. Most capability exists in the two companies; the integration layer is the genuinely new work.

**Feasibility — Realistic timeline to MVP versus this vision?**
A credible release-to-adoption MVP for the beachhead (digital-native SaaS running both tools) is achievable inside 12 months. The full governed, multi-buyer, regulated-grade platform described here is a 24-month-plus effort. The press release reflects the two-year vision, not the first deliverable; underwrite on the wedge, not the vision.

**Viability — Unit economics (CAC, LTV, payback)?**
Combined revenue is estimated at $350–500M (private, unverified). Selling both sides on one contract should lower blended CAC and lift LTV through higher retention and expansion via seats, MAU, and contexts. Actual CAC, LTV, and NRR are unverified: Pendo team to research response before underwriting.

**Viability — Revenue required in Year 1 / 2 / 3?**
SOM is $150–250M net new over 24 months, a planning number, not aspiration. A reasonable path: modest net-new in Year 1 as integration ships, the bulk landing in Years 2–3 as cross-sell compounds. Year-by-year targets must be set against measured attach rate, not assumed.

**Viability — Biggest risk to the business model?**
Cross-sell attach landing below 15–20%. Below that line, this reads as two point tools sharing a logo, and the acquisition premium is unjustified. Secondary risk: feature-management commoditization (Unleash, Flagsmith, cloud-native) pressuring LaunchDarkly pricing within 12 months, eroding one side's economics.

**Viability — Impact on PE exit story and valuation multiple?**
If the joined dataset becomes a defensible data moat and attach clears the threshold, Pendo re-rates from two point tools to a release-to-adoption category owner, supporting multiple expansion and a stronger strategic-acquirer or IPO narrative. If attach disappoints, the exit reverts to a sum-of-parts software multiple. Structure earn-outs and integration milestones against measured attach.

---

Sources
- Amazon Working Backwards: https://www.aboutamazon.com/news/workplace/working-backwards - press release structure and customer-first framing.
- Jobs To Be Done: https://hbr.org/2016/09/know-your-customers-jobs-to-be-done - buyer-job framing for personas and quotes.
- IDEO Desirability/Feasibility/Viability: https://designthinking.ideo.com - internal FAQ structure.
- When Code Gets Cheap, What Comes After SaaS? (Sean O'Neill): https://www.linkedin.com/pulse/when-code-gets-cheap-what-comes-after-saas-sean-o-neill-kfsve/ - data moat versus code defensibility for the joined-dataset thesis.
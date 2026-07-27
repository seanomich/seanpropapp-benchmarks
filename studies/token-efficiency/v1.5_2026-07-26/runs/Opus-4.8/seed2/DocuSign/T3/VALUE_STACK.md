**PART A - Value Stack Position**

The Value Stack is a layered view of where value is created and captured in the technology ecosystem serving DocuSign's ICP, from the cloud and foundation models at the base up through applications, systems of record, and the enterprise buyer at the top.

**Current value chain (mid-market deal-intensive buyer, today).** The end customer (a 200-2,000 employee company) pays est $20-60K/year across agreement tooling and receives faster, lower-risk deal closure. Below them: internal RevOps/legal ops teams who cobble together GenAI redline checks (low spend, high effort); point tools Spellbook/Robin AI (est $100-200/user/mo, Word-native redlining); CLM incumbents Ironclad/Icertis (est $50-150K+, redline rigor and repository); DocuSign itself (e-signature plus IAM/Navigator, the system of record for executed agreements); and beneath all of them horizontal LLM APIs (OpenAI, Anthropic) and cloud (AWS, Azure). DocuSign today is a **System of Record** play at the signature/repository layer, not a redlining-rigor application. The Workspace hypothesis is an attempt to climb one layer up into the negotiation/decision application without ceding the SoR position.

DocuSign's projected position: serve the mid-market sales ops/deal desk buyer, displace DIY GenAI stitching and partially the need for a standalone point tool, and create a new "negotiation-callable-at-signature" layer fed by Navigator data.

| Value Stack Layer | DocuSign's Role | Current Value Capture | 24-Month Outlook |
|---|---|---|---|
| End customer (mid-market) | Buyer/beneficiary | est $20-60K/yr per org | Holds (demand rises) |
| Focused Apps (Spellbook, Robin, Ironclad redline) | Competes, partly cedes | est $0.5-1B segment | Loser (code commoditizes redline) |
| System of Context (negotiation layer) | New entrant via Workspace | est $0 today, target $40-80M ARR | Winner if data moat lands |
| System of Record (Navigator/signature) | Owns | core of est $2.98B | Holds/Winner (sticky) |
| Horizontal LLM APIs | Buys | pass-through cost | Loser (margins compress) |
| Cloud infrastructure | Buys | pass-through cost | Holds (volume up) |

**PART B - Cost Curve Impact on This Proposition**

The Code Cost Curve is the observed trend of the cost to produce equivalent code output halving roughly every 12 months, driven by GenAI coding tools ([When Code Gets Cheap: What Comes After SaaS?](https://www.linkedin.com/pulse/when-code-gets-cheap-what-comes-after-saas-sean-o-neill-kfsve/)).

**1. What gets cheaper.** The suggestion/redline engine itself: clause comparison against a playbook, plain-language risk summaries, and "standard vs non-standard" classification are increasingly buildable on a foundation model in weeks, not years. A competitor or a customer's own RevOps team can replicate the *feature* cheaply. Generic clause libraries and risk explanations become near-free.

**2. What gets MORE valuable.** Three assets the curve cannot replicate: (a) **Navigator's data exhaust** from 1.6M customers' executed agreements, enabling benchmarked defaults and "what terms peers actually accept" that no standalone tool can see; (b) **point-of-signature placement and distribution** into the installed base (near-zero CAC); (c) **trusted, auditable workflow** (escalation routing, audit trail) that buyers will not entrust to a commodity LLM wrapper. Value migrates from code to data, placement, and trust.

**3. Timeline pressure.** Feature-level pricing pressure is the near-term risk: by **12 months**, the redline/suggestion layer is table stakes and cannot be charged for on its own merits. By **24 months**, if the Navigator-derived benchmarking moat and the documented negotiation API are not shipped and proven, the Workspace is an undifferentiated wrapper and the attach-premium thesis collapses. Must-haves by month 24: validated data-default superiority (Discovery Assumption 4), exception-routing/audit depth, and an exposed agent API as disintermediation insurance.

**PART C - Winners and Losers (1-3 Year Horizon)**

**Winners.** Owners of proprietary agreement data and the system of record: DocuSign (if it converts Navigator data into a moat), and Ironclad/Icertis at the enterprise where workflow depth and switching costs hold. Foundation-model and cloud layers win on volume.

**Losers.** Point tools competing purely on redline craft (Spellbook, Robin AI) face commodity pressure as the underlying capability halves in cost yearly; Robin's services-heavy model is most exposed. Generic LLM-wrapper startups lose pricing power fastest.

**Labor impact.** In-house counsel and contract-manager hours face near-term pressure: auto-clearance of standard terms reduces routine redline volume, compressing billable/headcount needs for repetitive review. This is the deskilling-veto risk flagged earlier and a genuine 1-3 year displacement of routine legal hours. Jevons dynamics (more contracts negotiated as it gets cheaper) may eventually expand demand, but near-term the routine-review labor pool is a loser.

**DocuSign's position.** Today it sits in the middle: protected at the SoR layer, exposed at the new application layer where it trails on craft. To land on the winning side it must compete on data and placement, not redline quality, and ship the benchmarking/API moats before the 24-month window closes.

**PART D - Jevons Paradox Assessment**

The Jevons Paradox holds that as efficiency in using a resource rises, total consumption of that resource tends to increase rather than fall ([Jevons paradox](https://en.wikipedia.org/wiki/Jevons_paradox)).

As negotiation/redline becomes cheap, total contract-negotiation volume will rise (more deals processed, more terms checked). The question is who captures that surplus. On the spectrum from **surplus capture** (essential, hard to substitute, pricing power holds) to **commodity pressure** (interchangeable, pricing collapses despite demand), the bare suggestion engine sits firmly at the commodity end. DocuSign's *placement plus data* sits closer to surplus capture: agents and humans still need a trusted, auditable place where negotiation terminates in a binding signature on benchmarked defaults, and that is hard to substitute.

To shift toward surplus capture: make the Navigator benchmark genuinely superior and exclusive, own the transaction-completion/audit layer that any agent must call, and price on the workflow *outcome* (cycle-time, auto-clearance rate) rather than per-redline. Owning where the agreement becomes binding, not where text is edited, is the defensible position.

**Sources**
- [When Code Gets Cheap: What Comes After SaaS?](https://www.linkedin.com/pulse/when-code-gets-cheap-what-comes-after-saas-sean-o-neill-kfsve/) - Value Stack and Code Cost Curve frameworks, moat migration from code to data/distribution.
- [Jevons paradox (Wikipedia)](https://en.wikipedia.org/wiki/Jevons_paradox) - surplus-capture vs commodity-pressure spectrum.
- [DocuSign IAM/Navigator](https://www.docusign.com/products/iam) - point-of-signature placement and data exhaust (marketing, treated skeptically).
- [Build vs Buy](https://www.linkedin.com/pulse/build-vs-buy-make-beer-taste-better-sean-o-neill/) - DIY replication threat assessment for the redline engine.
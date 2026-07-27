The Value Stack is a layered view of where value is created and captured in the technology ecosystem serving DocuSign's ICP: mid-market legal-ops and GCs buying contract negotiation and signature tooling.

**PART A - Value Stack Position**

Today's value chain in the negotiation-to-signature market, before the AI Workspace is at scale: **End Customer** (mid-market enterprises, 500-5,000 employees) pays $20-250K/yr for CLM and signature tooling and receives cycle-time reduction, risk control, and enforceability. **Internal legal teams + outside counsel** capture the largest spend (legal labor: hundreds of billions globally) doing manual redlining. **CLM incumbents** (Ironclad, Icertis, Sirion) capture est $2.5-3B. **AI-native drafting tools** (Harvey, Spellbook, Robin AI) are small but fast-growing. **DocuSign** captures est $3B FY revenue, mostly signature, with a thin, low-attach CLM/Navigator layer. DocuSign aims to displace manual redlining hours and per-seat AI drafting spend, and to create a new layer: cross-deal counterparty benchmarking plus an open negotiation API.

| Value Stack Layer | DocuSign's Role | Current Value Capture | 24-Month Outlook |
|---|---|---|---|
| End Customer (mid-market legal-ops) | Buyer it must convert from admin to GC/legal-ops | Pays $20-60K mid-market | Holds; spend shifts toward AI-native tools |
| Internal legal / outside counsel | Labor DocuSign automates | Largest spend pool | Loser (routine redlines) |
| System of Record (signature, storage, audit) | Core moat; Navigator repository | Bulk of est $3B | Winner; enforceability hard to replicate |
| Focused Applications (AI-native) | Direct threat on redline quality | Small, growing fast | Winner on features; loser on governance |
| Commodity Application SaaS (generic redlining) | DocuSign partly competes here | Eroding | Loser; collapses to near-zero price |
| Horizontal Platforms (LLM APIs) | DocuSign consumes, does not own | N/A | Winner (Anthropic, OpenAI) |

DocuSign today is primarily a **System of Record** play (signature, identity, enforceable storage), attempting to extend into a **Focused Application** (negotiation intelligence). It is not yet a Vertical SaaS with real moats in negotiation: the moat asset (executed-agreement corpus) is unconverted.

**PART B - Cost Curve Impact**

The Code Cost Curve is the observed trend of the cost to produce equivalent code output halving roughly every 12 months, driven by GenAI coding tools ([When Code Gets Cheap: What Comes After SaaS?](https://www.linkedin.com/pulse/when-code-gets-cheap-what-comes-after-saas-sean-o-neill-kfsve/)).

1. **What gets cheaper:** AI redlining, clause comparison vs. a playbook, clause summarization, risk-flagging UI, collaborative drafting surfaces. These are the visible features of the Workspace and are the most replicable: an AI-native or a customer's internal team can stand up "good enough" single-customer redlining on a foundation model within months. Generic clause intelligence trends toward commodity pricing.

2. **What gets MORE valuable:** The proprietary executed-agreement corpus converted to a queryable, de-identified benchmark ("what comparable counterparties actually accept"); enforceable signature, identity, and audit trail; the system-of-record position; and the trust/confidentiality infrastructure that lets aggregation happen legally. None of these fall with code costs. Cross-deal scale and trust are the durable surplus.

3. **Timeline pressure:** Pricing pressure on the feature layer is live now and bites within **12 months**. The Workspace's value proposition becomes materially weaker by **24 months** if the corpus is not converted into a trusted benchmark and read/write negotiation APIs are not shipped. By then, DocuSign risks relegation to the signature endpoint while agents and AI-natives own the negotiation decision. Must-haves by month 24: queryable benchmark (starting with each customer's own history to sidestep antitrust), open negotiation API, and instrumented cycle-time/out-of-policy proof.

**PART C - Winners and Losers (1-3 Year Horizon)**

**Winners:** Owners of proprietary data and trust, foundation-model and cloud providers (Anthropic, OpenAI, AWS, who sell the cheapening input), and any vendor controlling the enforceable transaction endpoint. DocuSign can be a winner if it monetizes its corpus and API.

**Losers:** Pure feature-layer vendors selling generic AI redlining with no system of record (commodity pressure); CLM incumbents whose differentiation was workflow software now cheap to build; and, honestly, **the legal labor pool that does routine redlining** (in-house contract reviewers, junior counsel, ALSP redline teams) faces near-term pressure on billable hours and headcount as the functional job automates. Jevons dynamics may expand total contracting activity later, but near-term displacement of routine review work is real.

DocuSign sits in the middle today: a strong system-of-record asset attached to a commoditizing feature layer. To land on the winning side it must convert the corpus to a paid benchmark and own the negotiation API agents transact through.

**PART D - Jevons Paradox**

The Jevons Paradox is the principle that as technology makes a resource more efficient to use, total consumption of it tends to rise rather than fall ([Jevons paradox](https://en.wikipedia.org/wiki/Jevons_paradox)). As AI makes negotiation cheap, total contracts negotiated and signed will rise. The question is who captures that surplus. At the "surplus capture" end, a product is essential and hard to substitute, so pricing power holds as volume grows. At the "commodity pressure" end, the product is interchangeable, so volume rises but price collapses.

DocuSign's feature layer sits near commodity pressure: redlining is substitutable. Its system-of-record and benchmark layers sit toward surplus capture: an enforceable, trusted endpoint with a unique cross-deal corpus is hard to substitute, and agents still need reliable, benchmarked transaction completion. To shift decisively toward surplus capture, DocuSign must (1) make the corpus a queryable benchmark no competitor can match, (2) own the negotiation API so rising agent-driven volume flows through DocuSign rather than around it, and (3) keep enforceability and trust as the settlement layer. Win those and rising volume lifts DocuSign; fail and it becomes the cheap signature utility under a thriving negotiation market.

**Sources**
- [When Code Gets Cheap: What Comes After SaaS? (Sean O'Neill)](https://www.linkedin.com/pulse/when-code-gets-cheap-what-comes-after-saas-sean-o-neill-kfsve/) - Value Stack framework, Code Cost Curve, data/trust moat over commoditizing features.
- [Jevons paradox (Wikipedia)](https://en.wikipedia.org/wiki/Jevons_paradox) - surplus capture vs. commodity pressure spectrum.
- Prior modules in this package (Competitive Landscape, ICP, JTBD, TAM, Gap Analysis) - corpus/API moat thesis, 12-24 month window, SOM, ACV figures. Confidence medium; no live web scan through early 2026.
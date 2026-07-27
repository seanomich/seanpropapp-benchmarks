The Value Stack is a layered view of where value is created and captured in the technology ecosystem serving DocuSign's ICP (mid-large enterprise legal and procurement teams), from cloud infrastructure at the base to the end customer at the top.

**Part A - Value Stack Position**

Today's pre-signature contract value chain, before the Workspace is at scale, runs roughly as follows. End customers (enterprise legal/procurement orgs) pay est $50K-250K/yr across CLM, e-signature, and legal-AI tooling, and receive faster, lower-risk deal closure plus audit defensibility. Above the raw infrastructure sit the players DocuSign touches:

| Value Stack Layer | DocuSign's Role | Current Value Capture | 24-Month Outlook |
|---|---|---|---|
| End Customer (enterprise legal/procurement) | Buyer it serves | Pays est $50K-250K/yr; gets cycle-time + risk reduction | Holds (more spend, more vendor choice) |
| Internal IT / DIY (GPT wrappers, spreadsheets) | Substitute threat | Near-zero today; rising | Winner as builder; pressures thin features |
| Systems Integrators / Prof Services | Deployment partner | CLM rollout fees | Loser (cheaper config) |
| Vertical SaaS w/ Real Moats | Aspirational position | Navigator benchmark data (nascent) | Winner if data density proven |
| System of Record / Context | DocuSign's IAM/Navigator core | e-sig est 85-90% of est $3B rev | Holds; the durable base |
| Focused Apps (AI-native) | Competitor (Spellbook, Robin AI, Harvey) | est $100-200/user/mo | Mixed; drafting commoditizes |
| Commodity App SaaS | Legacy CLM (SpringCM, LinkSquares) | Mid-six-figure deals | Loser (margin erosion) |
| Foundation Models / Cloud | Supplier (OpenAI, Azure, AWS) | Picks-and-shovels rent | Winner (surplus capture) |

DocuSign today is a **System of Record play** (signature + identity + repository) attempting to extend into a **Vertical SaaS with Real Moats play** via Navigator's cross-customer clause benchmarks. The Workspace is explicitly NOT a Focused Application play on drafting speed: per prior modules, that is Spellbook/Robin AI ground where DocuSign would be a worse copy. Its only defensible new layer is a proprietary data layer ("what terms are market") sitting atop its system-of-record base.

**Part B - Cost Curve Impact**

The Code Cost Curve is the observed trend of the cost to produce equivalent code output halving roughly every 12 months, driven by GenAI coding tools ([When Code Gets Cheap: What Comes After SaaS?](https://www.linkedin.com/pulse/when-code-gets-cheap-what-comes-after-saas-sean-o-neill-kfsve/)).

1. **What gets cheaper to replicate:** The Workspace's UI-layer features collapse fastest: clause redline suggestions, "explain this term," summarization, draft generation, generic position guidance, and Word-native editing UX. A competitor or a customer's own IT can stand up an LLM-over-your-own-documents redliner in 12-24 months. Anything that reasons only over a single customer's contracts is on the cheap side of the curve.

2. **What gets MORE valuable:** The cross-customer benchmark dataset (clause frequencies and agreed terms across est 1.6M organizations), the consent and antitrust-cleared aggregation pipeline that legally produces it, the signature/identity trust and audit trail, certified integrations, and IAM distribution into existing budget. None of these are produced by cheaper code; they are produced by data scale, legal posture, and installed base. As reasoning commoditizes, the scarce input becomes proprietary ground truth that models can reason over.

3. **Timeline pressure:** Pricing pressure on the feature layer arrives within **12 months** (point redliners undercut on per-seat AI). The current value proposition becomes materially weaker by **24 months** if the only thing shipped is internal review-assist, because by then DIY and Focused Apps match generic reasoning. To stay on the right side, two capabilities must be in place by month 24: (a) statistically credible per-clause/per-vertical benchmarks with confidence indicators, and (b) authenticated agent-callable benchmark endpoints so agents query DocuSign rather than route around it.

**Part C - Winners and Losers (1-3 Year Horizon)**

**Winners:** Foundation-model and cloud suppliers (surplus capture, rising token demand); owners of proprietary, hard-to-replicate datasets (Navigator IF density and consent are proven); agent-orchestration layers (Harvey, Ironclad) that could become the negotiation brain and relegate everyone else to utilities.

**Losers:** Legacy CLM with dated UX and code-heavy deployment (Icertis, SpringCM-style); systems integrators billing for configuration; pure drafting-speed point tools facing price compression; and the **legal labor pool itself**, where contract managers and junior in-house counsel face near-term pressure on billable hours and headcount as first-pass redlining automates (Jevons may later expand total contract throughput, but near-term displacement is real).

DocuSign sits **in the middle today**, anchored by a winning system-of-record base but exposed on the commoditizing feature layer. To move to the winning side, it must convert Navigator from a marketing claim into a proven, dense, agent-callable data standard before the 24-month window closes.

**Part D - Jevons Paradox Assessment**

The Jevons Paradox holds that as technology makes a resource more efficient, total consumption of it tends to rise rather than fall ([Jevons paradox](https://en.wikipedia.org/wiki/Jevons_paradox)).

As negotiation reasoning gets cheap, the volume of contracts actively negotiated and benchmarked will rise sharply (more deals get the scrutiny only high-value deals get today). DocuSign sits in the **middle of the spectrum**, currently drifting toward commodity pressure. If it sells generic AI review-assist, demand rises but pricing power collapses because the product is interchangeable with any LLM redliner. If it owns the authoritative answer to "is this term market," it moves toward surplus capture: the benchmark is essential, hard to substitute (no one else has the cross-customer corpus), and every additional negotiation, human or agent, must query it.

To shift toward surplus capture: prove per-clause benchmark density and credibility, lock in consent-based aggregation as a legal moat, and make the benchmark the metered, agent-callable source other tools pay to call. That converts the agent threat into a usage-priced channel rather than a disintermediation event.

Sources
- [When Code Gets Cheap: What Comes After SaaS? (O'Neill)](https://www.linkedin.com/pulse/when-code-gets-cheap-what-comes-after-saas-sean-o-neill-kfsve/) - Value Stack and Code Cost Curve framework; data and distribution as moat over commoditizing code
- [Jevons paradox (Wikipedia)](https://en.wikipedia.org/wiki/Jevons_paradox) - efficiency-driven demand expansion and surplus-capture vs commodity-pressure spectrum
- [Helmer's 7 Powers](https://7powers.com) - scale-economy and network-effect framing of the data-network moat
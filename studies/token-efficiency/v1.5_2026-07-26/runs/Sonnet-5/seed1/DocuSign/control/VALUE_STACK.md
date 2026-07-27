**The Value Stack** shows where value is created and captured across the technology ecosystem serving legal, procurement, and deal-desk buyers in DocuSign's target market, from raw compute up through the interface the end customer actually pays for.

| Value Stack Layer | DocuSign's Role | Current Value Capture | 24-Month Outlook |
|---|---|---|---|
| End Customer (Legal Ops, Deal Desk) | Pays subscription fees; receives cycle-time reduction and audit trail | Pays est $25-150K/year per account depending on segment; receives faster negotiation, lower legal cost-to-serve | Winner (more leverage as AI lowers their cost of switching) |
| System of Record (contract data, signature, audit trail) | DocuSign's core moat: owns the executed document and metadata | Captures majority of DocuSign's est $3B revenue today | Holds (durable if negotiation stays disconnected from record) |
| Vertical SaaS with Real Moats (Ironclad, Icertis) | Competitor; owns GC trust and legal-ops workflow depth | Icertis/Ironclad combined est $300-500M+ ARR in this segment | Holds short-term, pressured 24mo+ if AI commoditizes drafting |
| Focused Applications (Robin AI, Spellbook) | Competitor/disintermediation risk; AI-native redlining, no system-of-record lock-in | Smaller but fast-growing; est tens of millions ARR each, unverified | Loser as standalone tools unless they build record/API lock-in |
| Commodity Application Layer (first-pass redlining on standard paper) | DocuSign's proposed new capability | Not yet monetized; TAM sub-segment est $400-600M | Loser (commoditizing fastest, per Competitive Landscape module) |
| Horizontal Platforms / Negotiation API (agent-callable layer) | Unbuilt; the JTBD and Competitive Landscape modules flagged this as the gating gap | Zero today | Highest-leverage swing factor; winner if built, loser if ceded |
| Foundation Models (OpenAI, Anthropic, Google) | Supplier; DocuSign likely licenses rather than trains models | Captures model-layer economics regardless of who wins the application layer | Winner (structurally, across all verticals) |
| Cloud Infrastructure (AWS, Azure, GCP) | Supplier | Captures infrastructure spend | Winner (structurally) |

DocuSign sits today as a **System of Record play with a Commodity Application ambition bolted on**, not yet a Vertical SaaS play and not a Focused Application play. It owns the durable layer (executed contracts, signature, audit trail) but is proposing to extend into a layer (first-pass redlining) that is commoditizing fastest under the Code Cost Curve. This is the same structural position identified in the Positioning module: an adjacency claim, not a category claim.

**Part B: Cost Curve Impact**

The Code Cost Curve describes the observed trend of the cost to produce equivalent code output halving roughly every 12 months, driven by GenAI coding tools ([When Code Gets Cheap: What Comes After SaaS?](https://www.linkedin.com/pulse/when-code-gets-cheap-what-comes-after-saas-sean-o-neill-kfsve/)).

**What gets cheaper:** First-pass redline generation against a clause library, counter-proposal drafting on standardized paper (NDAs, order forms), and basic risk-flagging logic. These are exactly the capabilities Robin AI, Spellbook, and general-purpose LLM tools already deliver cheaply, and any competent engineering team can now prototype a redlining tool in weeks, per the Competitive Landscape module's non-vendor threat assessment.

**What gets MORE valuable:** The executed-contract system of record, cross-client negotiation benchmarking data aggregated across DocuSign's install base, enterprise security/compliance certifications, native embed distribution (Salesforce, Microsoft, Workday), and a published, audited negotiation API that makes DocuSign the trusted execution layer regardless of which model drafted the redline. None of these compress with cheaper code; they compound with usage and trust over time.

**Timeline pressure:** Pricing pressure on commodity redlining is already arriving (within 12 months) as Robin AI, Spellbook, and LLM tooling commoditize standardized-paper drafting. By 24 months, if DocuSign has not shipped validated GA-quality redlining plus a negotiation API, the workspace risks becoming a checkbox feature that loses on price and speed to point tools, while DocuSign gets relegated to signature/storage. By 36 months, if agentic tool builders have defaulted to routing around DocuSign to raw LLMs (per the JTBD module's Agentic Tool Builder finding), that disintermediation is difficult to reverse. The system-of-record moat buys time; it does not buy immunity.

**Part C: Winners and Losers (1-3 Years)**

**Winners:** Foundation model providers and cloud infrastructure (structural, capture value regardless of application-layer outcome); the System of Record layer generally, if it successfully becomes the audited execution point for AI-drafted terms; End Customers (falling AI cost lowers their price for negotiation speed).

**Losers:** Standalone AI drafting tools without record/API lock-in (Robin AI, Spellbook face long-term margin pressure unless they build platform moats); outside counsel and junior associate labor performing first-pass redlining on standardized paper (this labor pool faces near-term displacement pressure as AI redlining commoditizes, consistent with the agentic disruption framing); legal-ops-native CLM vendors (Ironclad, Icertis) if they fail to match AI drafting speed while DocuSign closes the credibility gap.

**Where DocuSign sits:** Currently closer to the losing side of this specific initiative (commodity layer, no API, unproven accuracy) despite sitting on a winning structural asset (system of record). What must change: validate redline accuracy at GA (per the Gap Analysis module's non-negotiable), then ship the negotiation API before Robin AI or Spellbook establish default agent-callable status.

**Part D: Jevons Paradox Assessment**

The Jevons Paradox holds that as technological progress increases the efficiency of resource use, total consumption of that resource tends to increase rather than decrease ([Jevons paradox, Wikipedia](https://en.wikipedia.org/wiki/Jevons_paradox)).

As AI-assisted negotiation gets cheaper, total contract negotiation volume handled by software should rise (more contracts get AI-assisted review that previously went unreviewed or sat in backlogs), consistent with the JTBD module's headcount-frozen pain point. The open question is who captures that expanded volume. DocuSign sits closer to the commodity-pressure end of the spectrum today: if it only offers redlining, it competes on a feature Robin AI and Spellbook already commoditize. It moves toward surplus-capture only if the executed-contract record, audit trail, and (eventually) the negotiation API become the layer every AI-drafted term must pass through to count as binding and defensible, the same logic that keeps a system of record valuable even as the applications built on top of it get cheap.

Shifting from commodity-pressure to surplus-capture economics requires exactly the sequence the Gap Analysis module already prescribes: validate accuracy, win the Contract Manager and Sales Ops beachhead for reference proof, then publish the API before a competitor's tool becomes the default. Skipping the API step is the single decision most likely to leave DocuSign on the commodity-pressure side permanently, since agent-callable negotiation would then route around the system of record entirely.

**Sources**
- When Code Gets Cheap, What Comes After SaaS?: https://www.linkedin.com/pulse/when-code-gets-cheap-what-comes-after-saas-sean-o-neill-kfsve/ (Value Stack and Code Cost Curve framework applied throughout Parts A and B)
- Jevons paradox: https://en.wikipedia.org/wiki/Jevons_paradox (Part D framing)
- Prior modules: Competitive Landscape, Jobs To Be Done, Gap Analysis (API gap, accuracy uncertainty, non-vendor threat pacing referenced throughout)
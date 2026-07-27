The Value Stack is a layered view of where value is created and captured in the technology ecosystem serving DocuSign's ICP: at the top, the enterprise paying to negotiate contracts; below it, the tools, data, and infrastructure that make negotiation work, each layer with its own pricing power as code costs fall.

**PART A - Value Stack Position**

Today's value chain for mid-market and enterprise contract negotiation, before the Workspace is at scale: an **enterprise legal/RevOps buyer** (est $1.5–2B reachable spend pool) pays for faster, lower-risk deals and receives cycle-time and compliance; **outside counsel and legal-ops consultancies** capture est $20K–200K per client reviewing non-standard terms; **CLM platforms** (Ironclad, Icertis, est $40K–1M per account) own the negotiation workflow surface; **DocuSign at the signature endpoint** (est $2.8B revenue) captures the execution moment but not the upstream decision; **Microsoft Copilot/Word** (bundled, est $30/user/mo) owns the editing surface; **foundation models and cloud** (OpenAI, Anthropic, Azure/AWS) sit beneath all of it. DocuSign aims to displace outside-counsel spend on standard terms and the CLM negotiation layer, and to create a new cross-customer benchmarking layer no single-firm player can.

| Value Stack Layer | DocuSign's Role | Current Value Capture | 24-Month Outlook |
|---|---|---|---|
| End Customer (enterprise legal/RevOps) | Buyer it must serve | Pays est $15K–250K/yr per account for velocity + risk control | Holds; demand rises |
| Internal IT / DIY build | Threat to assistant layer | None today | Loser (build cost collapses) |
| Outside Counsel / Legal-Ops SI | Displaces on standard terms | est $20K–200K/client | Loser (partial displacement) |
| CLM negotiation surface (Ironclad/Icertis) | Direct competitor | est $40K–1M/account | Holds, margin pressure |
| System of Record (governed workflow + audit) | Core right-to-win | Embedded in signature rail | Winner if shipped |
| Cross-customer clause data/benchmarking | New layer it can uniquely create | Asserted, not yet monetized | Winner if productized |
| Commodity drafting/redline UX | Competes, should not anchor here | Low | Loser (Copilot to near-zero) |
| Foundation Models / Cloud | Buys as input | Cost, not capture | Winner (surplus capture) |

DocuSign today is a commoditizing **System of Record for execution** trying to extend into a **System of Record for the negotiation decision** plus a thin new **proprietary-data layer**. It is precisely NOT a Focused Application play: leading with redline UX puts it in the losing commodity layer. Its only durable position is governed workflow-of-record plus the clause-data layer.

**PART B - Cost Curve Impact**

The Code Cost Curve is the observed trend of the cost to produce equivalent code output halving roughly every 12 months, driven by GenAI coding tools ([When Code Gets Cheap: What Comes After SaaS?](https://www.linkedin.com/pulse/when-code-gets-cheap-what-comes-after-saas-sean-o-neill-kfsve/)).

**What gets cheaper.** The replicable parts are the editing surfaces: AI redlining inside a document, clause suggestion, single-contract summarization, version control UI, and routing forms. A competitor or a mid-market customer's IT team can stand up a Word-plus-LLM redline assistant cheaply, and Copilot already ships this at near-zero marginal price. The drafting/redline UX that a standalone Workspace is naturally built to win on is exactly the layer collapsing toward zero.

**What gets MORE valuable.** Assets that cheaper code cannot manufacture: the cross-customer clause-and-outcome corpus from est 1.6M accounts plus Lexion/Iris (uncopyable benchmarking, "your terms vs market"); the governed approval logic, audit trail, and compliance trust at enterprise scale; the embedded signature-to-CRM workflow of record; and the distribution relationship with budget holders who already pay DocuSign. As editing commoditizes, proprietary data, governance, and trusted distribution are where surplus concentrates.

**Timeline pressure.** Pricing pressure on the drafting layer is arriving now (12 months) via Copilot/Spellbook. The current value proposition becomes materially weaker by roughly **24 months** if the only differentiator remains the negotiation interface. To stay on the winning side, by 24 months DocuSign must have shipped: (1) a documented, agent-callable negotiation API (read/write clause and approval primitives); (2) a productized benchmarking layer drawing on the corpus; and (3) governed auto-clear/exception-routing tied to the audit-to-signature trail. Miss these and it defends a commodity feature under a Copilot price umbrella.

**PART C - Winners and Losers (1-3 Year Horizon)**

**Winners:** owners of proprietary contract-outcome data and governed transaction-of-record (DocuSign if it executes; foundation-model and cloud layers as surplus-capturing inputs). Categories selling trust, audit, and benchmarking gain pricing power because cheap code raises demand for governed negotiation but cannot replicate the data.

**Losers:** commodity drafting/redline tools and any UI-only assistant (Spellbook-class point tools squeezed by Copilot); pure-play CLM that fails to defend a data moat faces margin compression. The clearest near-term **labor displacement** is the outside-counsel and paralegal-review pool on standard terms: as governed auto-clear scales, billable hours and contract-review headcount face downward pressure on hours and wages over 1-3 years. Jevons dynamics (cheaper contracting expands total contract volume) may later lift demand for higher-judgment legal work, but near-term displacement of routine review is real and should not be soft-pedaled.

DocuSign sits **on the boundary today**: incumbency and data put it near the winning side, but a redline-UX-led launch would drop it into the losing commodity layer. What must change: lead with workflow-of-record and the data/API moat, not the editor.

**PART D - Jevons Paradox Assessment**

The Jevons Paradox holds that as technology makes a resource more efficient, total consumption of it tends to rise rather than fall ([Jevons paradox](https://en.wikipedia.org/wiki/Jevons_paradox)). As AI makes contract negotiation cheaper and faster, total negotiated-contract volume will increase. The question is who captures that surplus. On the spectrum from surplus-capture (essential, hard to substitute, pricing power holds) to commodity-pressure (interchangeable, pricing collapses despite rising demand), DocuSign's drafting/redline surface sits at the commodity end: interchangeable with Copilot, demand rises but price falls. Its governed system of record plus proprietary benchmarking data sits toward the surplus-capture end: essential to making a deal trusted and final, hard to substitute, and the rail agents must call. To shift toward surplus capture, DocuSign must move monetization off the editor and onto the data, the governance/audit guarantee, and the agent-callable API, so that rising contract volume flows through a layer only it owns rather than through a commoditized interface buyers can replace.

Sources
- [When Code Gets Cheap, What Comes After SaaS? (Sean O'Neill)](https://www.linkedin.com/pulse/when-code-gets-cheap-what-comes-after-saas-sean-o-neill-kfsve/) - Value Stack and Code Cost Curve layer-by-layer framework.
- [Jevons paradox (Wikipedia)](https://en.wikipedia.org/wiki/Jevons_paradox) - efficiency-consumption principle applied to contract volume.
- [DocuSign FY2024 / IAM / Lexion investor disclosures](https://investor.docusign.com) - installed base, revenue, and clause-data assets underpinning layer positions.
- [Microsoft 365 Copilot pricing](https://www.microsoft.com/microsoft-365/copilot) - near-zero marginal price reference for the commoditizing editing layer.
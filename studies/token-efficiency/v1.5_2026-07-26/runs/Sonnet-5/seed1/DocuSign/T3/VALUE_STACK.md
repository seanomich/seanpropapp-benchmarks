**The Value Stack maps where value is created and captured across the technology layers serving the legal ops / GC buyer, from raw AI infrastructure up through the tools counsel actually touches.**

Today, before any negotiation workspace ships, value in this chain flows as follows: the End Customer (GC/legal ops buyer at a mid-market or enterprise company) pays roughly $15K-150K/year in CLM and eSignature subscriptions and receives faster contract turnaround and reduced legal risk exposure, a real and non-zero value capture since they would otherwise burn far more in outside counsel hours. Foundation model providers (OpenAI, Anthropic, Microsoft/Azure OpenAI) capture value by licensing the underlying language models that power clause detection, collecting API/compute fees regardless of which CLM vendor wins. Vertical SaaS incumbents with real moats, Icertis in particular, capture premium ACVs (est $150K+) from enterprise risk/compliance depth that took years to build. System of Record players, DocuSign (signature+repository) and Ironclad (workflow+repository), capture recurring platform fees by owning the record that legal, sales, and finance all touch. Focused AI-native applications (Luminance, Spellbook, Robin AI, ContractPodAi's Leah) capture smaller but growing fees ($100-500/user/month) by attacking the redlining task directly, unencumbered by legacy signature infrastructure. Commodity application layers (Microsoft Copilot in Word) currently capture no direct contract-specific revenue, bundled free into M365, but exert downward pricing pressure on everyone above.

DocuSign's AI Contract Negotiation Workspace aims to move DocuSign from a System of Record play (own the signed document) toward a System of Context play (own the negotiation history that produces the document), displacing none of the layers above outright but attempting to absorb Focused Application value into the System of Record layer.

| Value Stack Layer | DocuSign's Role | Current Value Capture | 24-Month Outlook |
|---|---|---|---|
| End Customer (GC/Legal Ops) | Buyer | Pays $15K-150K/yr, gets cycle-time + risk reduction | Winner (more leverage, more options) |
| Foundation Models (OpenAI, Anthropic, Azure) | Supplier to all vendors | Captures compute/API fees regardless of CLM winner | Winner |
| Internal IT / DIY builds | Threat, not role | Currently near-zero (12-24mo build effort) | Holds (still non-trivial to replicate corpus-benchmarked accuracy) |
| Microsoft Copilot (Commodity App layer) | Indirect competitor | Bundled free in M365, no discrete revenue | Winner on distribution, Loser on monetization |
| Focused Applications (Luminance, Spellbook, Robin AI, ContractPodAi) | Direct competitor | est $100-500/user/mo, growing fast | Loser medium-term (get squeezed or acquired as incumbents add negotiation) |
| Vertical SaaS w/ Real Moats (Icertis) | Direct competitor | est $150K+ ACV, enterprise risk library moat | Holds (moat is compliance depth, not code) |
| System of Record/Context (DocuSign, Ironclad) | DocuSign's target position | DocuSign: 1M+ customer base, IAM/Navigator attach | Winner if benchmarks ship; Holds/Loser if not |

DocuSign sits precisely at the boundary between System of Record and a nascent System of Context: it owns the signed artifact and the customer relationship, but has not yet proven it owns the negotiation intelligence layer that would make it indispensable before signature, not just after.

**Part B**

The Code Cost Curve describes the cost to produce equivalent code output halving roughly every 12 months, driven by GenAI coding tools ([When Code Gets Cheap: What Comes After SaaS?](https://www.linkedin.com/pulse/when-code-gets-cheap-what-comes-after-saas-sean-o-neill-kfsve/)).

What gets cheaper: basic clause-deviation detection against public templates, simple redlining UI, and Word-plugin style review tools, exactly what Spellbook/Robin AI and Microsoft Copilot already ship cheaply. Any vendor can now stand up a "flag risky clauses" feature in months, not years.

What gets more valuable: DocuSign's proprietary corpus of negotiated-and-signed contracts (not just signed, or just public templates), the audit trail linking redline to final signature, and Icertis-style regulatory/compliance depth. None of these compress with code cost; they compound with data volume and trust built over years.

Timeline pressure: by 12 months, "AI redlining" itself will be table stakes and undifferentiated (Copilot, Spellbook already there). By 24 months, if DocuSign has not published disclosed accuracy benchmarks and shipped a stable negotiation-state API, the workspace risks being perceived as a feature checkbox rather than a defensible platform, per the Gap Analysis module's critical-path findings. The moat must be the corpus and the closed-loop system of record, not the AI feature itself.

**Part C**

Winners: foundation model providers (capture regardless of who wins CLM), Icertis and other deep-moat vertical incumbents (compliance depth resists commoditization), and DocuSign if it converts corpus advantage into disclosed proof. Losers: standalone Focused Application vendors without a system of record (Spellbook, Robin AI, Luminance risk margin compression or acquisition), and junior contract-review labor whose manual redlining hours get displaced over the next 1-2 years (a near-term labor loser, even if Jevons effects expand total legal-tech demand later). DocuSign sits closer to winner today on distribution, but on the losing side of "unproven" until benchmarks and API ship.

**Part D**

The Jevons Paradox holds that as a resource becomes cheaper to use, total consumption of it rises rather than falls ([Jevons paradox](https://en.wikipedia.org/wiki/Jevons_paradox)).

As AI redlining gets cheaper, total contract negotiation volume processed by software (not outside counsel) will likely rise. DocuSign sits closer to the surplus-capture end of the spectrum than pure commodity pressure, because it controls the closed loop from redline to signature and a data corpus competitors cannot replicate quickly, but it is not there yet: without disclosed benchmarks, it risks sliding toward commodity pressure alongside every other "AI redlining" vendor. Shifting fully toward surplus capture requires publishing verifiable accuracy data and shipping the negotiation-state API before Microsoft normalizes "good enough" for free.

Sources:
- [When Code Gets Cheap: What Comes After SaaS?](https://www.linkedin.com/pulse/when-code-gets-cheap-what-comes-after-saas-sean-o-neill-kfsve/) - Code Cost Curve and Value Stack framework applied throughout Parts A and B
- [Jevons paradox (Wikipedia)](https://en.wikipedia.org/wiki/Jevons_paradox) - definition applied in Part D
- Prior module outputs (Competitive Landscape, Gap Analysis, Market Sizing) - competitor positioning, ACV figures, and critical-path findings referenced, not re-verified this session
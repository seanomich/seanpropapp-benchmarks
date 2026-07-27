The Value Stack is a layered view of where economic value is created and captured across the technology and services ecosystem serving DocuSign's enterprise legal, revenue, and procurement buyers, from the end customer down through applications, platforms, models, and infrastructure.

**Current Value Chain (Before AI Negotiation Workspace at Scale)**

| Player Category | Example | Est. Annual Value Captured | Role |
|---|---|---|---|
| End Customer | Enterprise legal/revenue/procurement teams | Pays est $50K-$400K/yr per enterprise account; receives cycle-time compression and reduced risk exposure, likely capturing several multiples of spend in avoided cost | Buyer, ultimate demand source |
| Outside Counsel / Legal Consultancies | Law firms doing contract review | est $500M+ of mid-market/enterprise spend at risk of redirection | Manual clause review, largest cost pool being disintermediated |
| CLM Incumbents | Icertis, Ironclad, Agiloft | est $400-600M combined revenue (private, estimated) | System of record + negotiation workspace |
| AI-Native Point Tools | Juro, Spellbook, Robin AI | est <$100M combined revenue | Drafting/redlining features only |
| Foundation Model Providers | OpenAI, Anthropic, Google | Embedded API spend inside every vendor's cost stack, not billed directly to buyers | Supplies the AI capability everyone builds on |
| DocuSign (today) | Signature + nascent Navigator/IAM | est $3B+ total revenue, majority from signature/repository, negotiation attach unproven | Trust/repository incumbent expanding upstream |

DocuSign today captures value primarily as the signature system of record; it does not yet meaningfully capture negotiation-stage value, which flows mostly to outside counsel and, secondarily, to CLM incumbents. Its projected position (per prior Gap Analysis) is to displace outside-counsel hours and CLM negotiation seats by fusing AI redlining with Navigator's clause data and the existing signature trust layer.

**DocuSign's Position in the Value Stack**

| Value Stack Layer | DocuSign's Role | Current Value Capture | 24-Month Outlook |
|---|---|---|---|
| End Customer (Legal/RevOps/Procurement) | Buyer, budget owner | Pays $50K-400K/yr; gains bargaining power as tools commoditize | Winner |
| Outside Counsel (SI/Professional Services analog) | Displaced function | est $500M+ contract-review spend at risk | Loser |
| In-House DIY (ChatGPT + Word) | "Good enough" free substitute | Suppresses willingness to pay, no direct revenue | Holds, mild Loser |
| Agreement System of Record | DocuSign's core asset (signature + Navigator) | Majority of DocuSign's $3B+ revenue | Winner if data moat holds |
| Vertical SaaS w/ Real Moats | Icertis, Ironclad, DocuSign Navigator | est $400-600M combined | Winner (moat = clause/obligation data, not UI) |
| Focused Applications (AI-native) | Juro, Spellbook, Robin AI | est <$100M combined | Loser (redlining commoditizes fastest) |
| Commodity Application SaaS | Adobe Sign, Dropbox Sign | Low margin, price pressure | Loser |
| Horizontal Platforms | Salesforce, SAP, Workday (Evisort) | Bundling power, embedded distribution | Winner |
| Foundation Models | OpenAI, Anthropic, Google | Captures via API spend structurally | Winner |
| Cloud Infrastructure | AWS, Azure, GCP | Captures via compute/storage at scale | Winner |

DocuSign sits today as a **System of Record** play, not yet a "Vertical SaaS with Real Moats" or "Focused Application" player. The negotiation workspace itself is a Focused Application capability it is layering on top of an existing System of Record asset; the moat has to come from Navigator's data and the audit trail, not the redlining feature.

**Part B: Cost Curve Impact**

The Code Cost Curve describes the cost to produce equivalent code output halving roughly every 12 months as GenAI coding tools mature ([When Code Gets Cheap](https://www.linkedin.com/pulse/when-code-gets-cheap-what-comes-after-saas-sean-o-neill-kfsve/)).

Gets cheaper: AI-assisted redlining, clause summarization, basic obligation extraction, and template drafting all become near-free; any competitor or in-house team can stand up "AI redline my NDA" in weeks using off-the-shelf LLM APIs, echoing the Build vs Buy dynamic Sean O'Neill describes.

Gets more valuable: Navigator's structured clause/obligation dataset drawn from DocuSign's actual signed-contract corpus, the signature audit trail (the concrete answer to the GC liability fear), embedded CRM/ERP distribution, and cross-client clause benchmarks.

Timeline: by 12 months, redlining/summarization is table stakes and cheaply replicable, eroding any pitch based on AI quality alone. By 24 months, if Navigator hasn't become a genuine proprietary data and API moat, developers and mid-market buyers route around DocuSign with cheap point tools, per the Gap Analysis's build-around risk. By 36 months, the full negotiation-to-signature workflow is commoditized unless the audit trail is the default trust layer buyers assume, not a differentiator they must be sold on.

**Part C: Winners and Losers (1-3 Years)**

Winners: end customers (rising bargaining power); foundation model and cloud providers (structural toll takers); CRM/ERP bundlers (Salesforce, Workday/Evisort); CLM platforms that build genuine clause-data moats (Icertis, DocuSign if it executes).

Losers: outside counsel and contract-review labor pools face real near-term pressure on billable hours as redlining automates, particularly for template-heavy work (NDAs, MSAs, order forms); AI-native point solutions without distribution or data (Juro, Spellbook, Robin AI); generic e-signature commodity tools.

DocuSign sits between these poles: strong on installed base and trust, exposed on the negotiation feature itself. It moves to the winning side only by converting Navigator and the audit trail into infrastructure other tools must call, not a UI feature competing on AI quality.

**Part D: Jevons Paradox**

The Jevons Paradox holds that as a resource becomes cheaper to use, total consumption rises rather than falls ([Jevons paradox](https://en.wikipedia.org/wiki/Jevons_paradox)).

As AI-assisted contracting gets cheaper, total contract volume negotiated with AI assistance will likely grow, but DocuSign only captures a disproportionate share of that growth if its audit trail and clause data are essential and hard to substitute, closer to the surplus-capture end of the spectrum. The redlining feature alone sits at the commodity-pressure end, easily replicated. Shifting toward surplus capture requires making Navigator's dataset and audit trail the default trust layer other CLM and AI tools must plug into via API, rather than competing feature-by-feature on redlining quality.

Sources
- [When Code Gets Cheap: What Comes After SaaS?](https://www.linkedin.com/pulse/when-code-gets-cheap-what-comes-after-saas-sean-o-neill-kfsve/) - Value Stack and Code Cost Curve framework used throughout Parts A and B.
- [Build vs Buy](https://www.linkedin.com/pulse/build-vs-buy-make-beer-taste-better-sean-o-neill/) - informed the DIY-replication risk assessment in Part B.
- [Jevons paradox](https://en.wikipedia.org/wiki/Jevons_paradox) - definitional source for Part D.
- Competitor and market revenue figures are estimates from model knowledge (no live filing/web research performed this session); treat as directional, not verified, consistent with prior modules' caveats.
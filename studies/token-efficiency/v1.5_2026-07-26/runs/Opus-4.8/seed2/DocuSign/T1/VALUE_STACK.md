**Part A - Value Stack Position**

The Value Stack is a layered view of where value is created and captured in the technology ecosystem serving DocuSign's ICP, from cloud infrastructure at the base to the enterprise legal/revenue teams who buy at the top.

Today, before the Workspace is at scale, the value chain for mid-market commercial-agreement teams runs roughly: enterprises (the End Customer) pay est $15–40K/year for agreement tooling and receive faster, lower-risk deal execution; internal legal-ops teams DIY redlining in Word/email at near-zero marginal cost; AI-native CLM vendors (Ironclad, Spotdraft, Lexion) capture est $20–150K ACV for negotiation/review; Microsoft sits underneath at est $30/seat as the drafting surface; foundation-model and cloud layers (OpenAI/Anthropic, Azure/AWS) capture the compute spend. DocuSign today captures signature/IAM dollars (~$3B revenue) but thin pre-signing value. The Workspace aims to displace ungoverned Word/email redlining and point AI-redliners, and to create a new layer: governed approved-position scoring tied to binding signature.

Where the Workspace sits in the ICP's stack:

| Value Stack Layer | DocuSign's Role | Current Value Capture | 24-Month Outlook |
|---|---|---|---|
| End Customer (mid-market legal/revenue) | Buyer; receives velocity + risk control | est $15–40K/yr per account | Holds (gains leverage) |
| Internal Legal-Ops / DIY | Competes against | Near-zero marginal cost | Winner (cheaper to self-serve) |
| Focused AI Apps (Ironclad, Spotdraft) | Direct rival | est $20–150K ACV | Loser (redline UI commoditizes) |
| System of Record (signature + obligation) | DocuSign core asset | Embedded in ~$3B base | Winner (data gravity) |
| Governed Negotiation Layer (new) | The land grab | est $0 today → $40–120M ARR | Winner if APIs/trust ship |
| Drafting Surface (Word/Copilot) | Frenemy/competitor | est $30/seat bundled | Winner (owns work surface) |
| Foundation Models / Cloud | Input cost | Pass-through | Winner (surplus capture) |

DocuSign is precisely a **System of Record play extending into a governance/data layer**, not a Focused Application. Its defensibility comes from owning the corpus + audit + signature record, not from the redline UI, which is a commoditizing Focused-Application capability.

**Part B - Cost Curve Impact**

The Code Cost Curve is the observed trend of the cost to produce equivalent code output halving roughly every 12 months, driven by GenAI coding tools ([When Code Gets Cheap: What Comes After SaaS?](https://www.linkedin.com/pulse/when-code-gets-cheap-what-comes-after-saas-sean-o-neill-kfsve/)).

**What gets cheaper:** Redline-suggestion UI, clause summarization, first-draft generation, plain-language explanation of a single edit, and Word/email ingestion. Any competitor (or a prospect's internal team) can stand up a serviceable AI redliner against a single uploaded playbook in weeks. This is the commoditizing top layer.

**What gets more valuable:** The accumulated, non-code assets. Cross-customer approved-position history and past-deal outcomes (a corpus that cannot be coded into existence). Explainable, GC-trusted governance that survives audit. The unified signature + identity + obligation record as the authoritative source of what was actually agreed. Clause-level read/write and event APIs that make DocuSign the control point agents must plug into. Trust infrastructure for a legally-skeptical buyer rises in value as raw generation becomes free.

**Timeline pressure:** Pricing pressure on the redline-feature layer arrives within **12 months** as Microsoft Copilot bundles AI redlining at near-zero switching cost. The current value proposition becomes materially weaker by **24 months** if the only thing shipped is a workspace UI. To stay on the winning side, by month 18–24 DocuSign must have in place: validated explainable scoring against the customer's own playbook, a defensible corpus advantage, and shipped clause-level/playbook APIs so the corpus generates data gravity rather than leaking to whoever owns the API surface. Full platform displacement of DocuSign's SoR by a coded substitute remains a 2–3+ year, low-probability risk for non-technical buyers.

**Part C - Winners and Losers (1-3 Year Horizon)**

**Winners:** Microsoft (owns the work surface where negotiation happens, bundles AI at scale); foundation-model and cloud providers (Jevons surplus); SoR owners with proprietary corpus and trust/audit (DocuSign's intended position); enterprise buyers (more leverage, lower prices).

**Losers:** Pure-play AI redline apps whose differentiation is the suggestion UI (Spotdraft/Lexion-style, pricing compression). Heavy-implementation CLM (Ironclad/Icertis) where AI erodes the services moat. Critically, the **paralegal/contract-manager and junior legal-ops labor pool**: tools that auto-score and clear redline queues compress near-term demand for manual review hours, with wage and headcount pressure on routine contract work over 1-3 years. Jevons dynamics (more contracts negotiated because it is cheaper) may expand demand longer-term, but the near-term displacement is real and should be stated honestly.

DocuSign today sits **mid-spectrum**: it owns winning assets (SoR, signature, base distribution) but its current pre-signing value is thin and exposed. To move firmly to the winning side it must convert the corpus and APIs from roadmap to shipped reality before the redline layer fully commoditizes.

**Part D - Jevons Paradox Assessment**

The Jevons Paradox states that as technology makes a resource more efficient to use, total consumption of that resource tends to rise rather than fall ([Jevons paradox](https://en.wikipedia.org/wiki/Jevons_paradox)).

As AI makes contract negotiation dramatically cheaper, the total volume of agreements actively negotiated will rise (terms once accepted unread now get scored). The question is who captures that surplus. On the spectrum from surplus-capture (essential, hard to substitute, pricing power holds) to commodity-pressure (interchangeable, pricing collapses despite rising demand), the **redline-feature layer sits at the commodity-pressure end** - more redlines scored, but per-feature price falls toward Copilot's bundle. The **trusted system-of-record + governed-corpus layer sits toward surplus-capture**: every additional negotiated agreement must still be authoritatively recorded, audited, and signed somewhere, and that destination is sticky and hard to substitute.

To shift from commodity pressure toward surplus capture, DocuSign must make the corpus and governance the indispensable, non-substitutable layer: own the approved-position history across deals, be the explainable audit authority a GC will defend, and own the API control point so rising agent-driven negotiation volume routes through DocuSign rather than around it. Win the transaction-and-trust layer, concede the suggestion UI.

**Sources**
- [When Code Gets Cheap: What Comes After SaaS? (Sean O'Neill)](https://www.linkedin.com/pulse/when-code-gets-cheap-what-comes-after-saas-sean-o-neill-kfsve/) - Value Stack framework, Code Cost Curve, moat disruption layers.
- [Build vs Buy (Sean O'Neill)](https://www.linkedin.com/pulse/build-vs-buy-make-beer-taste-better-sean-o-neill/) - DIY-threat and acquire-vs-build framing for the reasoning layer.
- [Jevons paradox (Wikipedia)](https://en.wikipedia.org/wiki/Jevons_paradox) - definition and surplus-capture vs commodity-pressure spectrum.
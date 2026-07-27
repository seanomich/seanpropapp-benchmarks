**Part A - Value Stack Position**

The Value Stack is a layered view of where value is created and captured across the technology ecosystem serving Cursor's ICP (professional engineering orgs), from the cloud compute beneath to the enterprise that buys software at the top.

**Current value chain, today (pre-scale).** The End Customer is the engineering org (est $3–5B/yr enterprise pool, est $300–600/dev/yr), paying for shipped software and receiving velocity and lower onboarding cost. Beneath them: Internal IT / DIY (negligible spend in this category; nobody builds their own IDE). Foundation Models (Anthropic, OpenAI; tens of billions in inference/API revenue) supply the intelligence and currently capture the largest, fastest-growing surplus. Cloud Infrastructure (AWS, Azure, GCP; hundreds of billions) sits at the base, capturing durable rent. Horizontal Platforms / dev infra (GitHub, npm) capture distribution. Cursor today inserts itself as a Focused Application sitting on top of foundation models, intermediating the developer's daily workflow and capturing est $500M+ ARR, value it splits with its model suppliers via inference COGS.

| Value Stack Layer | Cursor's Role | Current Value Capture | 24-Month Outlook |
|---|---|---|---|
| End Customer (eng org) | Buyer / beneficiary | Pays est $300–600/dev/yr; gets velocity | Holds (demand rises) |
| Internal IT / DIY | Not contested | Negligible | Holds (no DIY threat) |
| Focused Application (AI-native IDE) | **Cursor's home today** | est $500M+ ARR | Loser unless moat deepens |
| System of Record / Context | Aspirational (apply/edit telemetry, repo memory) | Minimal today | Winner if captured |
| Foundation Models | Supplier + substitute | Largest surplus | Winner (holds pricing power) |
| Horizontal Platforms (GitHub/CI) | Integration / rival distribution | Copilot bundling | Winner (distribution) |
| Cloud Infrastructure | Base rent | Durable | Winner (essential) |

Cursor today is a **Focused Application** play, not yet a System of Record. Its defensibility thesis depends entirely on migrating downward into the System-of-Context layer (proprietary apply/edit data, codebase memory, agent audit trail) that suppliers cannot cheaply copy.

**Part B - Cost Curve Impact**

The Code Cost Curve is the observed trend of the cost to produce equivalent code output halving roughly every 12 months, driven by GenAI coding tools ([When Code Gets Cheap: What Comes After SaaS?](https://www.linkedin.com/pulse/when-code-gets-cheap-what-comes-after-saas-sean-o-neill-kfsve/)).

**1. What gets cheaper (easier to replicate).** The IDE shell and autocomplete UX (Cursor forked VS Code; rivals fork the same base); single-file and multi-file edit flows; chat-over-codebase; basic agent loops. As frontier models improve, the editor experience that is Cursor's strongest job becomes the most replicable, and model providers ship it natively from below.

**2. What gets MORE valuable.** Proprietary apply/edit telemetry (the fast-apply and Composer-class training data no rival has); a trusted enterprise governance and audit surface (SSO, privacy mode, SOC2, model-routing transparency); embedded distribution and daily habit at scale; and the unified GUI-plus-headless seam neither pure-IDE nor pure-CLI rivals own. None of these are produced by cheap code; they come from data, trust, and account control.

**3. Timeline pressure.** Margin pressure is already here (sub-12-month): model-provider bundling and Copilot distribution compress per-seat willingness-to-pay against rising inference COGS. By **24 months**, if Cursor's proprietary models are not carrying a rising share of inference at near-frontier quality, and if the System-of-Context data moat plus enterprise governance are not in place, the current value proposition weakens materially: Cursor becomes a reseller of a commoditizing input. Required by then: proprietary near-frontier apply/edit + agent models, a documented headless API, and proven velocity instrumentation that makes the value CFO-defensible.

**Part C - Winners and Losers (1-3 Year Horizon)**

**Winners:** Foundation model providers (Anthropic, OpenAI) capturing surplus as both suppliers and substitutes; Cloud infrastructure (durable rent); Microsoft/GitHub (bundled distribution into procurement-cleared accounts); and End Customers (cheaper, faster software). Any vendor owning a proprietary data-and-model flywheel plus enterprise trust gains pricing power.

**Losers:** Pure editor/autocomplete layers without a data moat (commoditized toward free); subscale fragmented IDE rivals (JetBrains AI, Replit at the margin). The impacted **labor pool, junior and mid-level developers**, faces near-term pressure on hiring, hours, and wages as output-per-engineer rises; honest near-term displacement, even if Jevons dynamics later expand total demand for software.

**Where Cursor sits:** straddling the line. It wins on product love and the GUI-plus-headless seam, but its home layer (Focused Application) is being commoditized from below. To land on the winning side it must convert developer love into a System-of-Context moat (proprietary models on unique telemetry) and clear the enterprise governance veto before model providers reach the same developers.

**Part D - Jevons Paradox Assessment**

The Jevons Paradox holds that as efficiency of using a resource rises, total consumption of that resource tends to increase rather than fall ([Jevons paradox](https://en.wikipedia.org/wiki/Jevons_paradox)).

As code gets cheaper, total software built rises sharply, so demand for coding tooling expands. The question is whether Cursor captures that surplus or sees pricing collapse despite volume. On the spectrum from surplus capture (essential, hard to substitute, pricing power holds) to commodity pressure (interchangeable, demand rises but price falls), Cursor today sits in the **middle, drifting toward commodity pressure**: its core editor job is substitutable, its key input is rented from competitors, and per-seat WTP is under bundling pressure. The risk is the airline outcome (more flights, thin margins), not the essential-supplier outcome.

**Shift toward surplus capture requires:** (1) owning a proprietary apply/edit dataset and near-frontier models so intelligence is partly produced, not rented, cutting COGS and supplier dependence; (2) becoming the System of Context (codebase memory, agent audit trail) that raises switching costs; (3) winning enterprise governance so the buyer treats Cursor as essential infrastructure, not an interchangeable seat. Achieve these and Jevons-driven volume converts to durable margin; fail, and rising demand flows past Cursor to the model providers and bundled incumbents.

**Sources:**
- [When Code Gets Cheap: What Comes After SaaS?](https://www.linkedin.com/pulse/when-code-gets-cheap-what-comes-after-saas-sean-o-neill-kfsve/) - Value Stack and Code Cost Curve framework (Parts A, B, C).
- [Jevons paradox](https://en.wikipedia.org/wiki/Jevons_paradox) - surplus-capture vs commodity-pressure framing (Part D).
- [Helmer's 7 Powers](https://7powers.com) - cornered resource / scale economies for the data-and-model flywheel.
- Cursor financials press-sourced (The Information, Bloomberg, TechCrunch, 2025); moderate confidence, no filings exist.
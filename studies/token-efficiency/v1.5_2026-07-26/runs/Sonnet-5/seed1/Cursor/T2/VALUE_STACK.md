The Value Stack maps where value is created and captured across the technology layers serving software engineering organizations, from the enterprises buying tools down to the foundation models underneath them.

**Current Value Chain (Pre-AI-Native-Coding-at-Scale)**

End Customer (engineering orgs, e.g. Shopify, Stripe, Instacart): pays est $10-16B annually across the category (per Market Sizing) for developer tooling; receives faster shipping velocity and reduced headcount pressure. Non-zero value capture is real here: these orgs would not renew if velocity gains didn't exceed cost, and the reported 2025 usage-credit backlash shows they will push back hard when the exchange feels unfavorable.

GitHub/Microsoft (System of Record + Horizontal Platform): captures value by owning the code repository and CI/CD substrate, then bundling Copilot into existing Microsoft 365/GitHub agreements at near-zero incremental sales cost, roughly $10-39/seat/month.

Foundation Model Labs (OpenAI, Anthropic, Google): capture value as the compute-intensive intelligence layer; every Cursor subscription dollar flows partly through to them via API/token costs, making them simultaneous suppliers and competitors, as flagged in Competitive Landscape.

Focused AI-native applications (Cursor, Windsurf, Replit Agent, Devin): capture value by packaging model intelligence into a superior workflow; this is where Cursor sits today.

Open-source commodity layer (Cline, Continue): captures no direct revenue but exerts constant downward price pressure on the paid tier above it.

Cloud infrastructure (AWS/Azure/GCP): captures a small, stable margin hosting all of the above; least exposed to disruption from either side.

| Value Stack Layer | Cursor's Role | Current Value Capture | 24-Month Outlook |
|---|---|---|---|
| End Customer (Eng Orgs) | Buyer/beneficiary | Receives velocity gains, pays est $10-16B category-wide | Holds (value grows, share of it shifts) |
| Foundation Models (OpenAI, Anthropic, Google) | Supplier + competitor | Captures majority of token spend passed through Cursor | Winner (near-term); pricing power intact |
| System of Record/Context (GitHub/Microsoft) | Distribution incumbent | Bundled Copilot rides existing seat revenue | Winner (distribution moat, not product moat) |
| Focused Applications (Cursor, Windsurf, Devin) | Cursor's current position | est several hundred million ARR, high growth | Holds-to-Loser without governance moat |
| Commodity/Open-source (Cline, Continue) | Price-anchor competitor | Near-zero direct capture, high indirect pressure | Winner on adoption, Loser on monetization |
| Cloud Infrastructure | Enabler | Stable utility margin | Holds |

Cursor sits as a **Focused Application** today: differentiated packaging of others' intelligence, not a System of Record. Its 10x-bolder ambition (Positioning module) is to become a System of Context, the substrate every agent runs inside, but per the Competitive Landscape module that reliability threshold is unproven at enterprise scale.

**Part B: Cost Curve Impact**

The Code Cost Curve is the observed trend of the cost to produce equivalent code output halving roughly every 12 months, driven by GenAI coding tools ([When Code Gets Cheap](https://www.linkedin.com/pulse/when-code-gets-cheap-what-comes-after-saas-sean-o-neill-kfsve/)).

**What gets cheaper:** autocomplete and inline-edit ("Tab", "Cmd+K"), the exact capabilities foundation labs and open-source tools already replicate; basic single-file agent execution; and, per the Gap Analysis module, the internal-build path itself (a well-resourced eng org can now build a passable internal VS Code extension in weeks, not quarters).

**What gets MORE valuable:** cross-codebase reliability tuned on telemetry from thousands of orgs, enterprise trust infrastructure (SOC 2, audit trails, model-dependency disclosure, per Gap Analysis), and workflow lock-in from admin-grade cost governance. None of these are code-generation problems; they are trust and data-network-effect problems that cheaper code cannot dissolve.

**Timeline pressure:** pricing pressure on the editor-UX layer is already visible (2025 credit backlash, free Cline/Continue). At 12 months, commodity substitutes will match most individual-developer JTBD. At 24 months, if the cost-attribution dashboard and compliance certification (Gap Analysis MSP) are not shipped, Cursor's enterprise value proposition weakens materially, since Copilot's bundled distribution wins by default. By 36 months, autonomous Devin-class agents could compress the entire "assisted coding" category if reliability closes.

**Part C: Winners and Losers (1-3 Years)**

Winners: foundation model labs (pricing power on intelligence itself); GitHub/Microsoft (distribution moat independent of product quality); any vendor owning enterprise trust and cost-governance data.

Losers: undifferentiated editor-UX vendors with no governance layer; junior/offshore developer labor pools performing routine, boilerplate-heavy work, which agentic tools directly substitute at scale, real near-term wage and hiring pressure, even if Jevons dynamics eventually expand total demand for software; open-source tools that drive adoption but capture no revenue.

Cursor sits closer to "at risk" than "winner" today: strong on the layer getting commoditized fastest (editor UX), unproven on the layer that would protect it (trust infrastructure). It must ship the cost dashboard and disclosure layer (already scoped as MSP) within the 12-18 month compliance window to move up-stack.

**Part D: Jevons Paradox Assessment**

The Jevons Paradox holds that as a resource becomes more efficient to use, total consumption of it rises rather than falls ([Wikipedia](https://en.wikipedia.org/wiki/Jevons_paradox)). Cheaper code should expand total software output and developer-tool spend, not shrink it.

Cursor sits closer to the commodity-pressure end of the spectrum than the surplus-capture end: its core deliverable, generated code, is the exact resource being commoditized, and its suppliers are also its rivals. Shifting toward surplus capture requires owning something that stays scarce as code gets cheap: enterprise trust data, cross-org reliability benchmarks, and cost-governance workflows that competitors cannot instantly replicate. Closing the CTO/InfoSec gap identified across ICP, JTBD, and Gap Analysis is precisely the mechanism for that shift.

**Sources**
- [When Code Gets Cheap: What Comes After SaaS?](https://www.linkedin.com/pulse/when-code-gets-cheap-what-comes-after-saas-sean-o-neill-kfsve/) - Value Stack and Code Cost Curve framework applied throughout.
- [Jevons paradox, Wikipedia](https://en.wikipedia.org/wiki/Jevons_paradox) - definition applied in Part D.
- Prior modules (Initial Framing, Market Sizing, Competitive Landscape, JTBD, Gap Analysis) - used for revenue figures, pricing-backlash evidence, and governance-gap findings; no new external research conducted this module.
The Value Stack maps where value is created and captured across the layers serving Cursor's ICP (professional engineering organizations), from cloud infrastructure at the base to the enterprise buyer at the top, and shows which layers hold pricing power as code costs collapse.

**PART A - Value Stack Position**

**Current value chain (today, before AI-native coding is fully at scale)**

| Layer | Who (examples) | Value Captured Today | Ecosystem Role |
|---|---|---|---|
| End Customer (eng org) | Stripe, Ramp, mid-market SaaS firms buying seats | Pays est $240–500/dev/yr tooling; receives faster shipping, higher output-per-engineer | Funds the entire stack; transacts because velocity gains exceed cost |
| Internal IT / DIY builds | In-house "Copilot wrapper" teams over lab APIs | Diverts est $5–8B latent build spend | Substitute threat; rarely matches retrieval/UX quality |
| Vertical SaaS w/ moats | GitHub/Microsoft (Copilot), JetBrains | Copilot est $1B+ ARR run-rate; bundled distribution | Incumbent default; owns procurement relationship |
| Focused Application (AI-native) | Cursor, Windsurf, Replit | Cursor est $500M+ ARR | New value layer: codebase-context + governance over models |
| Foundation Models | Anthropic, OpenAI, Google | est $20B+ combined API/run-rate revenue | Generation engine Cursor rents; also a direct competitor (Claude Code, Codex) |
| Cloud Infrastructure | AWS, Azure, GCP, CoreWeave | est $250B+ cloud; compute for training/inference | Base layer; captures surplus regardless of who wins above |

**Cursor's position and overlay**

| Value Stack Layer | Cursor's Role | Current Value Capture | 24-Month Outlook |
|---|---|---|---|
| Focused Application (AI-native IDE) | Primary play: context + governance layer | est $500M+ ARR, category-leading growth | Holds, IF context/governance moat deepens |
| System of Context (codebase graph) | Aspirational ownership: proprietary retrieval/index | Embedded in product, not separately monetized | Winner, the one layer agents still need |
| Vertical SaaS w/ moats | Competes against Copilot's bundle | Displacing at user layer, not procurement layer | Contested, Copilot holds the budget gate |
| Foundation Models | Renter + entrant (Composer, Supermaven) | Margin-dilutive pass-through today | Loser-to-neutral, owning models defends margin |
| Commodity completion/autocomplete | Table-stakes feature | Near-zero standalone value | Loser, fully commoditized by labs |

Cursor today is a **Focused Application** play (the AI-native startup layer) attempting to migrate into a **System of Context** play. It is not yet a System of Record (it does not own the durable source of truth; Git and GitHub do) and not yet Vertical SaaS with a real moat (the moat, proprietary context, is real but shallow versus incumbents at enterprise depth). The investment thesis is precisely this migration: from Focused Application (replaceable) to System of Context (the layer that survives cheap generation).

**PART B - Cost Curve Impact**

The Code Cost Curve is the observed trend of the cost to produce equivalent code output halving roughly every 12 months, driven by GenAI coding tools ([When Code Gets Cheap: What Comes After SaaS?](https://www.linkedin.com/pulse/when-code-gets-cheap-what-comes-after-saas-sean-o-neill-kfsve/)).

**1. What gets cheaper for Cursor's prospects/competitors.** Raw code generation and completion (a direct function of the rented model); building a thin Copilot-style internal wrapper; terminal-native agentic task completion (labs ship this directly); and shallow autocomplete. As generation approaches free, Cursor's most visible features become the least defensible.

**2. What gets MORE valuable.** The codebase-context/retrieval graph tuned across millions of repos; multi-model routing and spend-control economics (matters more as usage explodes under Jevons); enterprise governance and trust infrastructure (privacy, audit, data-residency); and bottom-up distribution/brand among developers. When generation is free, the scarce goods are context, control, and trust.

**3. Timeline pressure.** Pricing pressure is the 12-month risk: labs bundle agents into Pro/Max plans and compress per-seat value. Partial displacement of the programmatic/CLI job is the 12–24 month risk. Material weakening of Cursor's value proposition if no new moat is built lands at roughly 24 months: by then the codebase-context layer must be demonstrably proprietary, at least one owned model must anchor margin, and governance must clear enterprise procurement. Full IDE-workflow displacement is a 2–3 year question and far from certain. Margin erosion arrives well before product obsolescence.

**PART C - Winners and Losers (1-3 Year Horizon)**

**Winners.** Foundation labs (demand for tokens rises even as unit price falls; they also capture the agentic workflow directly) and cloud infrastructure (compute demand compounds regardless of which app wins). Among applications, whoever owns the System of Context, Cursor's target, gains pricing power because agents still need reliable, governed access to a specific codebase.

**Losers.** Commodity autocomplete vendors; thin "ChatGPT-for-code" wrappers with no context moat; and pure seat-based pricing models as value migrates to consumption. The displaced labor pool: junior and mid-level engineering roles face near-term pressure on hiring volume and wage growth as output-per-engineer rises and teams ship more with fewer people. Jevons dynamics (cheaper software expands total software demand) may reverse this over 3+ years, but the near-term displacement on junior hiring is real and should not be soft-pedaled.

**Cursor's position.** Straddling the spectrum: winning at the user/Focused-Application layer, exposed at the rented-model layer. To land on the winning side it must convert the context layer from a feature into proprietary, defensible infrastructure and shift monetization from pure seats toward governed consumption it controls, before the labs lock in the agent workflow.

**PART D - Jevons Paradox Assessment**

The Jevons Paradox holds that as efficiency in using a resource rises, total consumption of that resource tends to increase rather than fall ([Jevons paradox](https://en.wikipedia.org/wiki/Jevons_paradox)). As code gets radically cheaper to produce, the world will write far more software, not less, expanding total demand for coding tools.

Cursor sits in the **middle of the spectrum, tilting toward commodity pressure today**. At the surplus-capture end, a producer's output is essential and hard to substitute, so demand rises and pricing power holds. At the commodity-pressure end, the product is interchangeable, so demand rises but pricing collapses. Cursor's risk: if it remains a beautiful interface over rented models, exploding demand flows through it to the labs and clouds (who capture the surplus) while Cursor competes on interchangeable UX, the commodity-pressure outcome.

**Shifting toward surplus capture** requires owning something agents cannot route around: the proprietary codebase-context graph (the System of Context that makes Cursor's edits reliable on a specific repo), the governance and trust fabric enterprises standardize on, and enough owned-model capacity to anchor margin rather than pass it through. If Cursor owns the context and control layers, rising software demand becomes its surplus to capture; if it owns only discovery-grade convenience, the surplus flows past it. The investor question reduces to whether the next 24 months prove the migration from interchangeable application to essential infrastructure.

Sources:
- [When Code Gets Cheap, What Comes After SaaS? (Sean O'Neill)](https://www.linkedin.com/pulse/when-code-gets-cheap-what-comes-after-saas-sean-o-neill-kfsve/) - Value Stack, Code Cost Curve, and moat-migration framing across all four parts
- [Jevons paradox (Wikipedia)](https://en.wikipedia.org/wiki/Jevons_paradox) - definition and surplus-capture-versus-commodity-pressure spectrum in Part D
- [Helmer's 7 Powers](https://7powers.com) - durability of context and switching-cost moats underpinning Parts A and C
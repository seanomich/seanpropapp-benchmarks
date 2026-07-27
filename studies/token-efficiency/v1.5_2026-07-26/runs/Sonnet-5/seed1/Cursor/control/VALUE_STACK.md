The Value Stack maps where value is created and captured across the technology ecosystem serving Cursor's ICP: from compute and models at the base, through applications, to the end customer who ultimately pays for outcomes.

Before agentic coding tools reached scale, the value chain looked like this: engineering orgs (End Customer) paid for IDEs, CI/CD, and code-review tooling largely to avoid hiring more engineers, capturing value in the form of shipped features and reduced headcount growth. GitHub (Microsoft) and GitLab owned the System of Record layer (where code and workflow live) and captured the largest share of budget via near-bundled pricing. Foundation model labs (Anthropic, OpenAI, Google) captured a growing share as inference spend rose. Commodity autocomplete (early Copilot, Tabnine) was a thin, easily-replicated layer. Cursor entered as a Focused Application: a faster, more agentic alternative to bundled Copilot, aiming to displace basic autocomplete and, over time, pull budget and workflow ownership away from the System of Record incumbents.

| Value Stack Layer | Cursor's Role | Current Value Capture | 24-Month Outlook |
|---|---|---|---|
| End Customer (engineering org, VP Eng/CTO) | Budget holder; pays for shipped output, not code volume | est $2-4B enterprise devtools spend contested across Copilot/Cursor/Claude Code | Holds; captures productivity surplus if tools keep improving |
| Internal IT / DIY builds | Threat: Copilot + API keys + Cline/Aider assembled in-house | Low direct spend, high opportunity cost if it works | Winner; DIY cost keeps falling |
| Systems Integrators / Professional Services | Minimal overlap with Cursor's ICP | Small, project-based | Loser; routine coding services shrink |
| System of Record / Context (GitHub, GitLab, Jira) | Cursor does not own this; sits adjacent | Captured by Microsoft/GitLab today | Cursor is a Loser here unless it builds one |
| Focused Applications (Cursor, Windsurf) | Cursor's current category | est $500M+ 2025 ARR (unconfirmed, per TAM module) | Winner short-term; Loser if features commoditize |
| Commodity Application SaaS (basic autocomplete) | Cursor's legacy entry point, now table stakes | Near-zero, undercut by free tools | Loser; fastest-commoditizing layer |
| Horizontal Platforms (multi-model orchestration/API) | Cursor's stated future direction | Not yet separately monetized | Winner, if achieved; contested by Claude Code, Codex |
| Foundation Models (Anthropic, OpenAI, Google) | Cursor's supplier and, increasingly, direct competitor | Tens of billions in enterprise API/subscription revenue | Winner; captures rising compute and model surplus |
| Cloud Infrastructure (AWS, Azure, GCP) | Underlying compute for training and inference | Large, stable, foundational | Winner; hardest layer to disrupt |

Cursor sits today as a Focused Application, not a System of Record and not yet a Vertical SaaS with a durable moat. It is attempting to move toward owning the trust and verification layer around AI-generated code, a distinct position from all four named layers above, but has not yet secured it.

The Code Cost Curve describes the observed trend of the cost to produce equivalent code output halving approximately every 12 months, driven by GenAI coding tools ([When Code Gets Cheap: What Comes After SaaS?](https://www.linkedin.com/pulse/when-code-gets-cheap-what-comes-after-saas-sean-o-neill-kfsve/)).

What gets cheaper: single-file autocomplete, basic chat-based editing, and boilerplate generation, already replicable via free tools (Cline, Aider) and direct model-provider APIs, per the Competitive Landscape module.

What gets more valuable: proprietary fine-tuned models trained on aggregate usage telemetry, enterprise trust infrastructure (SSO, VPC, audit trails), habit-formed switching costs among individual developers, and multi-model orchestration that hedges against any single lab's roadmap.

Timeline pressure: within 12 months, pricing on basic autocomplete compresses further toward zero, a trend already underway. Within 24 months, a reliable headless agent API/CLI becomes table stakes; if Cursor has not matched Claude Code's reliability by then, the Platform/DevOps persona (JTBD module) permanently defaults elsewhere, and that persona sets CI/CD defaults for the rest of the org. By 36 months, absent a proven trust/verification moat, Cursor risks becoming a UX layer atop infrastructure Anthropic and OpenAI sell directly to the same enterprise buyers.

Winners over 1-3 years: foundation model labs and cloud infrastructure providers, who capture rising compute and model demand regardless of which application layer wins; enterprises broadly, who ship more for less; and any coding tool that secures the trust/governance layer. Losers: commodity autocomplete vendors, systems integrators performing routine coding work, and, in the near term, junior and offshore developers performing repetitive coding tasks displaced by agentic tooling (wage and hours pressure over 1-3 years, a Jevons-driven demand rebound is plausible longer-term but not assured). Cursor sits between these poles today: ahead of commodity autocomplete, behind the labs and infrastructure layer. To move toward the winning side, it must convert usage data and trust infrastructure into a governance layer the model labs have no incentive to replicate per customer segment.

The Jevons Paradox holds that as technology makes a resource more efficient to use, total consumption of that resource rises rather than falls ([Jevons paradox](https://en.wikipedia.org/wiki/Jevons_paradox)). As code gets cheaper, total demand for software should rise, but not every producer captures that surplus. Cursor today sits closer to the commodity-pressure end of the spectrum: its core generation capability is substitutable by free tools and direct model access, limiting pricing power on that alone. Shifting toward surplus-capture requires owning something interchangeable tools cannot replicate, proprietary usage-trained models, enterprise audit/compliance infrastructure, and switching costs from deep workflow integration, so that rising total demand for AI-generated code flows through Cursor's trust layer rather than around it.

**Sources**

- When Code Gets Cheap, What Comes After SaaS?: https://www.linkedin.com/pulse/when-code-gets-cheap-what-comes-after-saas-sean-o-neill-kfsve/ - Code Cost Curve and Value Stack framework applied throughout
- Jevons paradox: https://en.wikipedia.org/wiki/Jevons_paradox - definition applied in Part D
- Prior modules (Competitive Landscape, JTBD, ICP, TAM) - referenced for Cursor positioning data and unconfirmed ARR figures, no new external sources consulted this module
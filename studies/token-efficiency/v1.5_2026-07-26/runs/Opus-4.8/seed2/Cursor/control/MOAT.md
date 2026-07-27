The Hamilton Helmer 7 Powers framework is a strategic model identifying the seven sources of durable competitive advantage that enable businesses to sustain above-normal returns over time (see [7 Powers](https://7powers.com/)).

**Overall defensibility read.** Cursor has one Power at 3 or above today: Branding, via genuine developer mindshare and category-defining m-share that drives near-zero-CAC bottom-up land. Everything else sits at 2, meaning early indicators without structural durability that a determined competitor (Microsoft) or supplier (Anthropic, OpenAI) could match within 12 months. The defensibility question is therefore stark: Cursor must convert developer love into data-rooted switching costs and a cornered Composer/usage-data resource before the commoditizing code-generation layer erodes the brand premium. The thesis is a race to build durable Powers, not a description of ones already held.

| Power | Score (1-5) | Trend | Assessment |
|---|---|---|---|
| Branding | **3** | ↑ | Strongest asset: Cursor is the recognized name in AI-native coding, driving viral bottom-up land at near-zero CAC (per ICP). But this is developer affinity, not compliance trust; a CISO will not yet bet governance on it, and brand love is fickle as rivals match UX. |
| Switching Costs | **2** | ↑ | Editor-anchored and easy to abandon today; developers keep model tabs open alongside (per JTBD). Durable switching cost would come from codebase-context data and audit history that does not transfer, but the governance/agent-runtime layer that creates it is immature (per Gap Analysis). |
| Cornered Resource | **2** | ↑ | Composer model plus proprietary usage data from millions of sessions is the only candidate for a resource rivals cannot access. Unproven: Composer parity and inference share are unverified (per Value Stack), and suppliers own frontier models outright. |
| Scale Economics | **2** | → | Data scale for Composer training and GTM efficiency exist, but engineering scale economies are eroding as AI compresses build cost. Microsoft's distribution scale (est 20M+ Copilot users, Azure/GitHub bundle) dwarfs Cursor's, so scale favors the incumbent here. |
| Process Power | **2** | → | Fast shipping cadence and AI-native product velocity are real but replicable; they are execution speed, not embedded operational capability. Enterprise audit, certification, and customer-success machinery (the durable form of this Power) are not yet built (per Gap Analysis). |
| Network Effects | **2** | → | No material cross-client data or marketplace effects; the product is largely single-tenant value. A community and MCP ecosystem exist but do not yet make the product meaningfully more valuable per added user. Weakest realistic path to a Power. |
| Counter-Positioning | **2** | → | Cursor's AI-native model is not something incumbents cannot copy: Microsoft already ships Copilot and could rebuild the surface without cannibalizing core revenue. Model providers face zero conflict shipping rival surfaces. No structural incumbent dilemma protects Cursor. |

The named moat types map as follows: Proprietary Data Moat → Cornered Resource (Composer/usage data); Activity Moat → Switching Costs; Complexity/Accountability Moat (governance, audit, SLAs) → Process Power and future Switching Costs; Speed Moat → Process Power. None is yet durable.

**PART B - DIY and Agentic Risks (Digital, 1-3 year horizon)**

| Capability | DIY Risk (Team+AI / Agents Only) | Time & Quality vs. Cursor | What They'd Miss |
|---|---|---|---|
| AI-native editor and multi-file edit UX | Low / Low | 12-36 mo; quality far below; uneconomic to own | Latency, flow-state reliability, indexing tuned over millions of sessions |
| Codebase context and retrieval | Low / Low | 12-24 mo; weak parity | Session-tuned retrieval quality |
| Agent governance, audit, policy | Med / Low | 6-12 mo partial; immature everywhere | Nothing yet; Cursor has not shipped a durable version (per Gap Analysis) |
| Direct model substitution (call Claude Code/Codex) | High / High | Available now; high quality for thin tasks | Workflow, governance, team admin: the layer Cursor must own |

The real threat is not rebuilding Cursor (uneconomic) but bypassing it: developers calling supplier models directly, commoditizing the thin assistant layer with pricing pressure inside 12 months.

Pitch to the skeptical CIO who says "my team could build this in 3 months with Cursor and Claude": You could assemble a working assistant in a quarter; you could not build codebase-scale retrieval tuned over millions of sessions, multi-file edit reliability, and the latency that keeps engineers in flow, the things that actually move PR throughput. That is a 12-36 month detour into a non-core product your best engineers should not be maintaining instead of shipping your roadmap. What you cannot build at all yet, and what you would actually be paying us for, is the governed agent runtime: permissioned agents, an exportable audit trail your CISO signs off on, and policy enforcement before merge. As autonomous agents touch production code, that accountability layer is the line item, not the autocomplete, and it is cheaper to rent than to build, certify, and keep current.

**PART C - Riskiest Assumptions (3-5 year value creation)**

1. **Enterprises pay a premium for agent governance over Microsoft's bundled Copilot default.** Must be true: governance becomes a funded budget line a CTO will defend against single-vendor consolidation. Credibility: unproven; current evidence is attitudinal, not behavioral (per Discovery Plan). This is the load-bearing assumption for the multiple.

2. **Composer reaches and holds quality parity at margin-relevant scale.** Must be true: Composer carries 50%+ of inference at acceptable quality with improving unit cost, converting supplier dependence into margin control. Credibility: capital-intensive and uncertain; the only credible path to a Cornered Resource Power.

3. **Developer love converts to org-wide contracts before procurement consolidates on incumbents.** Must be true: NRR above 115% with a repeatable land-to-enterprise motion (the Figma/Datadog path). Credibility: the bottom-up motion is proven; the top-down close against the Microsoft bundle is not.

Leadership credibility: the Anysphere team has executed exceptionally on product velocity and bottom-up growth (est $1B ARR trajectory), and is well-funded to attempt the Composer and governance builds. The open question is enterprise and security-product execution, a different muscle from prosumer delight, on which there is not yet a track record. The honest investor read: one durable Power today, a credible but unproven path to two or three more, and a team that has earned the benefit of the doubt on execution but not yet on enterprise defensibility.

**Sources**
- [Helmer's 7 Powers](https://7powers.com) - durable-advantage scoring framework for Part A
- [When Code Gets Cheap, What Comes After SaaS?](https://www.linkedin.com/pulse/when-code-gets-cheap-what-comes-after-saas-sean-o-neill-kfsve/) - Code Cost Curve compressing switching costs and the layer-that-survives-cheap-code thesis
- [Build vs Buy](https://www.linkedin.com/pulse/build-vs-buy-make-beer-taste-better-sean-o-neill/) - DIY build-versus-buy economics for the Part B CIO pitch
- Prior modules (Competitive Landscape, Value Stack, Gap Analysis, JTBD, Discovery Plan) - supplier-disintermediation risk, governance-layer maturity gaps, Composer dependency, and unvalidated buyer willingness-to-pay
**ICP Definition**

**Ideal target organization:** Digital-native and mid-market technology companies (50-2,000 engineers) in North America, Western Europe, and developer-dense Asia (India, Israel, parts of APAC). Software is the product or a core competitive lever; engineering velocity is a board-level metric. Maturity sweet spot is post-Series-B through pre-IPO scale-ups plus modern-stack mid-market enterprises already paying for developer tooling. Per Prompt 2, the largest budget pools sit in Startups/Scale-ups and Mid-market (est $3-4B each).

**Trigger events:** competitor shipping faster on AI-assisted velocity; a Copilot renewal or dissatisfaction; new VP Eng/CTO mandating AI adoption; a measured productivity gap; security/governance review forcing tool consolidation; a funding round with a hiring freeze that pushes "do more with the same headcount."

**Budget holder:** VP Engineering / CTO for Teams deals; CIO plus Security/Procurement for Enterprise. This is the same buying office that funds Copilot and broader dev tooling, so Cursor competes directly for an existing line item (buying-office adjacency, not net-new budget).

**Personas Table**

| Persona (Role, Influence) | Key Jobs & Pain Points | Cursor Fit |
|---|---|---|
| VP Eng / CTO (H) | Raise shipping velocity per engineer; justify tool spend with ROI; avoid lock-in and inference cost surprises | 5 - core economic buyer; velocity is the explicit value prop |
| Eng Manager / Tech Lead (H) | Standardize team workflow, enforce review/quality, onboard faster; pain: inconsistent AI output, governance gaps | 4 - strong daily value; needs admin/SSO/policy maturity |
| Senior / Staff Engineer (M) | Multi-file refactors, codebase chat, agentic execution; pain: context limits, model variance, flow interruption | 5 - the power user the product was built for |
| Security / Procurement Lead (M) | Data residency, privacy mode, SOC2, on-prem model options; pain: source code leaving boundary | 3 - improving but a friction point vs Microsoft/GitHub bundle trust |
| Platform / DevEx Engineer (Agentic, M) | Wire Cursor agents into CI, internal tools, MCP servers, scripted multi-repo edits via API/CLI | 4 - growing fast; depends on Cursor's programmatic surface maturity |
| Junior / Prosumer Dev (L, but high volume) | Learn faster, autocomplete, ship features; price-sensitive individual buyer | 4 - PLG beachhead; low ARPU, high funnel value |

**Agentic Tool Builder (12-month view):** Highly relevant and rising. As agentic coding moves from in-editor assist to programmatic, headless execution, the DevEx/platform engineer who builds and orchestrates coding agents becomes a distinct buyer. Cursor's defensibility increasingly depends on whether it owns this surface (CLI, agent APIs, MCP) or cedes it to Claude Code and Codex CLI, which target exactly this persona. Treat it as a strategic must-win, not an edge case.

**Who Are We Missing?**

The thesis over-indexes on the IDE-bound human developer. Three blind spots: (1) the **agent-as-user** future, where inference spend flows through CLIs and orchestration layers, not a forked editor, eroding the seat model. (2) **Regulated/air-gapped enterprises** excluded from SAM but holding est $2-3B; whoever solves on-prem/sovereign models first captures durable, high-ARPU accounts. (3) **Non-engineer builders** (PMs, analysts, designers shipping via natural language) expanding the buyer beyond Engineering's budget. Internal resistance is real: a Microsoft-standardized procurement office can block adoption even when developers prefer Cursor bottom-up.

Sources
- [Jobs To Be Done](https://hbr.org/2016/09/know-your-customers-jobs-to-be-done) - persona jobs and pain framing.
- [SlashData / GitHub developer population estimates](https://github.blog) - persona sizing basis.
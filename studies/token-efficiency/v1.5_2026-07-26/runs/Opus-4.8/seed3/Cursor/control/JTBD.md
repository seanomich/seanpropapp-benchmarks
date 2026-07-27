**Selected Personas for JTBD Deep Dive**

1. **VP Engineering / CTO** (Buying Office) - owns the seat budget and the output-per-engineer mandate; the economic buyer whose ROI question decides enterprise conversion.
2. **CISO / Procurement** (Buying Office) - gates enterprise deals on code privacy and vendor risk; the most common reason a bottom-up win fails to convert.
3. **Staff / Senior Engineer** (User) - the daily power user whose pull drives adoption; highest product fit and the source of all bottom-up momentum.
4. **Agentic Tool Builder / Integration Engineer** (User) - rising-influence persona embedding Cursor into CI and agent stacks; the expansion vector and the margin-risk vector at once.
5. **Platform / DevEx Lead** (remaining) - governs tooling and seat sprawl; the internal champion who operationalizes a managed rollout.

Selection prioritizes the largest budget pools (enterprise seat line via VP Eng, gated by CISO) and the most intense pain points (engineer daily friction, programmatic maturity).

**JTBD Analysis Table**

| Persona | Primary JTBD | Emotional/Social JTBD | Current Workaround | Switching Trigger |
|---|---|---|---|---|
| VP Eng / CTO | When I face a headcount freeze or growth target, I want to raise output-per-engineer measurably, so I can defend the eng budget to the board. | Eliminate fear of paying for unproven AI hype; be seen as the leader who modernized the org, not one who chased a fad. | GitHub Copilot already in budget; internal velocity dashboards; manual ROI guesswork. | A measured Copilot renewal showing flat usage, plus a visible internal team posting 20%+ velocity on Cursor. |
| CISO / Procurement | When I review a new dev tool, I want assurance that proprietary code is not exposed to third-party models, so I can approve without owning the breach risk. | Avoid being the person who signed off on a leak; be perceived as enabling, not blocking, engineering. | Block or restrict to privacy-mode seats; whitelist Copilot as the standardized default; demand on-prem. | Privacy mode plus SOC 2 plus data-residency guarantees clearing audit; a credible self-hosted/air-gapped option. |
| Staff / Senior Engineer | When I work in a large unfamiliar codebase, I want context-aware edits and refactors that actually compile, so I can ship features faster without breaking things. | Stop the frustration of hallucinated edits and lost context; be seen by peers as a high-leverage engineer, not a prompt babysitter. | Copilot autocomplete plus ChatGPT/Claude in a browser tab, copy-pasting context manually. | A single session where Cursor navigates the repo and lands a multi-file change cleanly that the incumbent could not. |
| Agentic Tool Builder | When I automate workflows, I want to invoke coding agents programmatically via CLI/API in CI, so I can run code generation and review without a human in the IDE. | Avoid being blocked by immature tooling; be recognized as the engineer who built the org's agent platform. | Stitch raw model APIs (Anthropic/OpenAI) into scripts; Claude Code or Codex CLI for terminal-native flows. | Stable, well-documented Cursor CLI/agent API with orchestration hooks and predictable cost controls. |
| Platform / DevEx Lead | When I roll out AI tooling org-wide, I want seat management, usage visibility, and policy enforcement, so I can kill shadow IT and control spend. | Eliminate anxiety over ungoverned spend spikes; be seen as running a disciplined, modern platform. | Manual seat audits; SSO via existing IdP; spreadsheet tracking of individual subscriptions. | Admin console with per-seat usage analytics and spend caps that matches enterprise governance expectations. |

**Agentic/Integration Note**

The Agentic Tool Builder makes API surface a first-class requirement, not a roadmap nicety. Cursor needs a stable, documented CLI and agent API with auth, orchestration hooks, and hard spend controls, because automated invocation amplifies pass-through inference cost and is where gross margin leaks fastest. If Cursor cannot be driven programmatically, this persona defaults to raw model APIs or Claude Code/Codex CLI, and the value migrates from Cursor's differentiated IDE to a commodity model call, eroding both lock-in and pricing power.

**Critical Assessment**

The core engineer JTBD (context-aware, compiling edits across large codebases) is real, intense, and genuinely well-served by Cursor today, which is why bottom-up pull works; the initiative is solving a right problem at the user layer. The danger is that the user JTBD and the buyer JTBD diverge: engineers want the best tool, but the VP Eng's actual job is defensible ROI versus an incumbent already in budget, and the CISO's job is risk avoidance, neither of which the editor experience alone resolves. Worse, the fastest-rising job (programmatic/agentic invocation) pulls value away from the IDE seat, Cursor's primary monetization unit, toward a layer where the foundation labs compete directly and margin is thinnest. So the right problem at the engineer level may be the wrong unit of value at the investor level: Cursor must win the buyer and governance jobs (privacy, usage visibility, spend control, self-hosting) to convert delight into durable enterprise revenue, or it risks being a beloved tool that cannot defend price as the job migrates to the agent layer.

Sources:
- [Jobs To Be Done (Christensen)](https://hbr.org/2016/09/know-your-customers-jobs-to-be-done) - JTBD framing of functional, emotional, and social dimensions
- [Cursor docs](https://cursor.com/) - CLI, background agents, enterprise controls (company-sourced, treat with skepticism)
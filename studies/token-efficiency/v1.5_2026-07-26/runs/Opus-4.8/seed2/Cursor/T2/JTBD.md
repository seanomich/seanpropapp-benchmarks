**Selected personas for JTBD deep dive** (B2B rules: 2+ Buying Office, 2+ User, 1 flex)

1. **VP Eng / CTO (Buying Office)** - controls the developer-tooling budget line and owns the enterprise ROI thesis; largest budget pool.
2. **Platform / DevEx Lead (Buying Office)** - governance gatekeeper who decides whether bottom-up love converts into a governed enterprise rollout and durable NRR.
3. **Senior Software Engineer (User)** - the daily user the product is built for; the bottom-up PLG wedge.
4. **Startup Founder / Eng Lead (User + Buying Office)** - highest love, lowest CAC, the PLG entry point and reference base.
5. **Agentic Tool Builder / Integration Engineer (flex)** - the single most important persona for the 12-month investment thesis; tests whether Cursor's value survives outside the editor.

Security/Compliance is excluded from the deep dive (structural veto, already covered in ICP); the Agentic persona carries more thesis-defining signal.

**JTBD Analysis Table**

| Persona | Primary JTBD ("When I... I want to... so I can...") | Emotional/Social JTBD | Current Workaround | Switching Trigger |
|---|---|---|---|---|
| VP Eng / CTO | When I face board pressure to show AI gains, I want tooling that measurably lifts output per engineer, so I can justify spend and headcount. | Anxiety over betting budget on unproven ROI; wants to be seen as the leader who modernized engineering, not one locked to Microsoft's default. | Copilot Enterprise (often bundled), plus internal velocity dashboards and anecdotal claims. | Demonstrable pilot velocity delta plus credible security/admin story; weak Copilot renewal. |
| Platform / DevEx Lead | When I roll out a tool org-wide, I want central seat management, policy, audit, and CI/CD integration, so I can standardize without governance risk. | Fear of tool sprawl and a failed rollout pinned on them; wants a reputation for shipping governed, scalable platforms. | Copilot Enterprise admin console; homegrown policy wrappers; SSO/SCIM enforcement. | Cursor ships enterprise admin, audit, RBAC, and SSO depth matching Copilot. |
| Senior Software Engineer | When I work in a large unfamiliar codebase, I want context-aware multi-file edits that stay in flow, so I can ship faster without breaking things. | Relief from drudgery and context-switching; wants to be seen as a high-output engineer, not someone leaning on a crutch. | Copilot autocomplete; ChatGPT/Claude in a browser tab; manual grep and search. | Noticeably better completion quality and codebase awareness day to day; peer adoption. |
| Startup Founder / Eng Lead | When I build with a small team under deadline, I want to ship features with fewer hands, so I can extend runway and hit milestones. | Survival anxiety on burn rate; wants to look capital-efficient to investors and the team. | Free Copilot tiers, cheaper assistants, raw frontier-model chat. | Clear time-to-ship gain at a price justified versus free; churns fast if value dips. |
| Agentic Tool Builder | When I automate engineering workflows, I want programmatic headless access to coding agents in my pipeline, so I can run tasks with no human in the editor. | Fear of betting on an editor-bound tool that gets bypassed; wants to be seen building future-proof infrastructure. | Claude Code, OpenAI Codex CLI, custom scripts against model APIs directly. | Cursor exposes a robust headless API/CLI at parity with model-provider agents. |

**Agentic/Integration Note:** Cursor's value is currently bound to its editor surface, where it has no first-class headless API for pipeline-driven execution. When a coding task cannot be invoked programmatically, the Agentic Tool Builder routes around Cursor entirely to Claude Code or Codex CLI, which both control the underlying models and run natively in CI. If autonomous, headless execution becomes the dominant agentic pattern within 12-24 months, an editor-only product risks being relegated to a human-in-the-loop niche while the higher-growth programmatic budget accrues to the model providers Cursor resells.

**Critical Assessment**

For the three highest-budget personas (VP Eng/CTO, Platform Lead, Senior Engineer), Cursor is solving the right job today: in-editor, codebase-aware, multi-file flow is a genuine and measurable improvement over Copilot, and the PLG wedge proves the pull. The mismatch is at the margins that determine the investment thesis, not the core product. The CTO's deepest job, proving ROI and controlling vendor lock-in, is only half-served because Cursor's enterprise governance and security posture still trail Copilot, and the Platform Lead's governance job is largely unmet today. Most consequentially, the Agentic persona's primary job, headless programmatic execution, is the one Cursor's editor-centric architecture is structurally weakest at, and it is the fastest-growing job. The honest read: Cursor solves the right problem for the present-day developer, but the jobs that compound into defensible enterprise revenue (governance) and the job that defines the next platform shift (headless agents) are precisely where the product is most exposed, and both sit closest to the budgets and model providers that decide long-term margin.

Sources:
- Clayton Christensen Jobs To Be Done: https://hbr.org/2016/09/know-your-customers-jobs-to-be-done - JTBD situation/motivation/outcome and emotional/social job framing.
- [Stack Overflow Developer Survey](https://survey.stackoverflow.co) - engineer tool adoption and workflow pain points informing User personas.
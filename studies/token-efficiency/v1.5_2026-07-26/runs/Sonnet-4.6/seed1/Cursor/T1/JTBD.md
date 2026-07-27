**Persona Selection** (B2B rules: 2 Buying Office, 2 User, 1 remaining)

1. **CTO/VP Eng** (Buying Office) - Controls $100-500K enterprise seat budgets; the make-or-block decision-maker for org-wide adoption.
2. **Eng Dir / Head of Eng** (Buying Office) - Mid-market deal sweet spot; PLG-to-team conversion is proven and repeatable.
3. **Staff/Senior SWE** (User) - Core product-market fit persona; primary bottom-up evangelist who drives upward adoption.
4. **AI/Agentic Tool Builder** (User) - Disproportionate seat expansion driver and the pathway from productivity tool to coding infrastructure.
5. **DevEx/Dev Platform Lead** (Remaining) - Enterprise security gatekeeper; SSO and audit logs are the unlock condition for org-level deployment.

**JTBD Analysis**

| Persona | Primary JTBD ("When I... I want to... so I can...") | Emotional/Social JTBD | Current Workaround | Switching Trigger |
|---|---|---|---|---|
| CTO/VP Eng | When I must maintain velocity through a headcount freeze, I want AI to multiply engineer output, so I can hit roadmap targets without new hires. | Anxiety: being outpaced by a competitor whose team is AI-augmented. Social: seen as the leader who found the productivity lever before needing headcount approval. | Copilot Business mandated top-down; isolated Cursor adoption tolerated at individual IC level. | Peer benchmark data showing measurable output lift; Cursor enterprise controls clearing internal procurement. |
| Eng Dir / Head of Eng | When my team ships slowly on a complex codebase, I want agentic multi-file editing with full context, so I can reduce review cycles and handholding. | Anxiety: team looks slow against cross-functional expectations. Social: engineering leader who ships hard projects on time and under budget. | GitHub Copilot inline suggestions plus ChatGPT for architecture questions; context-switching across tools kills flow. | One successful autonomous refactor that would have taken days; team seat economics that justify upgrade from Pro. |
| Staff/Senior SWE | When navigating an unfamiliar or fast-moving codebase, I want AI with full repo context, so I can move fast without reading every file manually. | Anxiety: looking slow in PR review or asking obvious architecture questions. Social: the engineer who ships fast and clean, without heroics. | Manual grep, internal wikis, ChatGPT with copy-pasted snippets; all degrade on large or constantly changing codebases. | One session where Cursor completes a non-trivial task they were dreading; immediate, visceral productivity shock. |
| AI/Agentic Tool Builder | When building automated coding pipelines, I want programmatic API access to Cursor's capabilities, so I can embed AI coding into CI/CD and internal tooling. | Anxiety: blocked by a vendor roadmap gap while shipping novel infrastructure. Social: architect of the team's AI-native engineering stack. | Anthropic or OpenAI APIs directly; custom wrapper tooling; accepts significant undifferentiated engineering overhead as the cost of control. | Stable, documented API with enterprise SLA and token pricing that pencils out at pipeline scale. |
| DevEx/Dev Platform Lead | When evaluating AI tools for enterprise rollout, I want SSO, audit logs, and data residency controls, so I can approve deployment without creating a compliance liability. | Anxiety: approving a tool that causes a data incident and owning the post-mortem. Social: pragmatic gatekeeper who enables engineers without exposing the company. | Blocking org-wide adoption; approving personal-use accounts only; defaulting to Copilot Business for M365 compliance already baked in. | SOC 2 Type II certification, SSO, audit logs, clear data handling agreement; Copilot renewal cycle as the forcing function. |

**Agentic/Integration Note**: The AI/Agentic Tool Builder requires a programmatic API surface (MCP or REST) with documented rate limits, token pricing, and enterprise SLAs. Without it, this persona builds on raw Anthropic or OpenAI APIs, bypassing Cursor entirely - and Cursor loses the seat expansion and ecosystem lock-in this persona would otherwise drive. An absent or unclear API roadmap is the primary barrier to Cursor becoming coding infrastructure rather than a UI productivity layer.

**Critical Assessment**: Cursor's JTBD clarity is strongest at the individual engineer layer, where full repo context plus agentic multi-file editing is a genuinely differentiated job from Copilot's inline autocomplete model. The structural risk is that the two highest-budget personas (CTO, DevEx Lead) are primarily solving management and compliance jobs, not coding jobs - and Microsoft's existing enterprise trust, M365 compliance infrastructure, and top-down distribution solve those jobs more credibly today. If Cursor cannot close the enterprise security and governance gap within 12-18 months, it faces a PLG ceiling: widely adopted at the individual level, blocked at the organizational level - trapping Cursor below the enterprise ARR multiples its $9B valuation implies. The agentic builder persona represents the most underappreciated escape route from that ceiling, but Cursor is currently leaving that job unmet with no public API roadmap.

**Sources**

*JTBD framework:*
- [Jobs To Be Done (Christensen, HBR 2016)](https://hbr.org/2016/09/know-your-customers-jobs-to-be-done) - Framework structure and persona analysis methodology

*Developer tooling context:*
- [Stack Overflow Developer Survey 2024](https://survey.stackoverflow.co/2024/) - VS Code adoption, developer tooling preferences; behavioral data on actual tool usage vs. stated preferences

*Methodology:*
- [When Code Gets Cheap, What Comes After SaaS?](https://www.linkedin.com/pulse/when-code-gets-cheap-what-comes-after-saas-sean-o-neill-kfsve/) - Value stack and infrastructure moat framing, relevant to agentic builder pathway
- [Hidden Revenue Leaks](https://www.linkedin.com/pulse/hidden-revenue-leaks-test-your-assumptions-sean-o-neill/) - Testing JTBD assumptions against behavioral evidence rather than stated preference
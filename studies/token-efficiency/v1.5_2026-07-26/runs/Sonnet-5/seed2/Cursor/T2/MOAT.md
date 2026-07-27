**Helmer's 7 Powers**, developed by Hamilton Helmer, is a strategic model identifying the seven sources of durable competitive advantage that let a business sustain above-normal returns over time (see [7 Powers](https://7powers.com)).

**Part A: Helmer's 7 Powers Assessment**

Only one Power, Switching Costs, currently scores at or above 3, and it is trending down as the Code Cost Curve compresses the cost of rebuilding workflow tooling. The mechanism is workflow habituation, Cursor's largest paid interactive-engineer base plus team-level shared rules and agent history, not data lock-in, so it erodes as CLI-native alternatives mature. With zero Powers durably above 3, current defensibility is structurally thin; the investment thesis depends on moving Process Power and Cornered Resource from 2 to 3+ within the next 12-24 months.

| Power | Score (1-5) | Trend | Assessment |
|---|---|---|---|
| Switching Costs | **3** | ↓ | Largest paid interactive-engineer base and team workflow habituation (shared rules, agent history) creates real friction to leaving. But it's implementation-complexity, not data lock-in: JTBD shows the Agentic/Integration persona already defecting to Claude Code/Codex CLI as rebuild cost compresses. |
| Network Effects | **2** | ↑ | Cross-client accept/reject data trains Cursor's proprietary Tab model, a mild network effect. But foundation labs collect similar signals via their own CLI tools, so the effect isn't exclusive, and Company Context flags this investment's strategic weight as unverified. |
| Cornered Resource | **2** | → | The custom-trained Tab model built on paid-user interaction data is a resource rivals lack direct access to. But Anthropic/OpenAI gather comparable code-interaction data through their own CLI tools, and its strategic importance remains unconfirmed. |
| Process Power | **2** | ↑ | Compliance/audit capability is Cursor's biggest current gap: SSO, audit trail, data residency are not yet shipped (Gap Analysis). Trend up only because MSP decisions commit to building SSO/SAML next; SOC2-equivalent certification remains a 6-12 month external gate. |
| Scale Economics | **2** | → | Engineering-cost scale economies are eroding industry-wide as AI compresses build cost (Value Stack). Cursor's bottom-up GTM is low-CAC, but Copilot's Microsoft/GitHub distribution is a larger structural acquisition-cost advantage Cursor cannot match. |
| Branding | **2** | ↓ | No enterprise trust premium yet: Security/Platform Engineers default to Copilot Enterprise's more mature compliance posture absent certification (JTBD, Gap Analysis). Trend down as Microsoft's enterprise brand and certification head start compound. |
| Counter-Positioning | **1** | ↓ | No business-model asymmetry: Copilot Workspace/Agent shows Microsoft can add agentic execution without cannibalizing revenue (Competitive Landscape). Trend down as Copilot's agent capability closes the interactive-UX gap that was Cursor's original edge. |

**Part B: Replication Risks (DIY and Agentic, Digital Value Chain)**

| Capability | DIY Risk (Team+AI / Agents Only) | Time & Quality vs. Cursor | What They'd Miss |
|---|---|---|---|
| Inline Tab autocomplete & chat editing | High / High | Immediate via Claude Code, Codex CLI, or OSS forks; matches basic quality within weeks | Latency/quality tuning from Cursor's proprietary accept/reject interaction data |
| Multi-file agentic execution (plan, edit, test, iterate) | Medium / High | 3-6 months (team+AI) or immediate but rougher (agents-only); functional, less polished orchestration | Production-hardened orchestration tuned on real usage feedback; guardrail work shifts to the team |
| Enterprise governance (SSO, audit trail, data residency, certification) | Low / Low | 12-24 months even for capable teams; Cursor itself hasn't shipped this yet | External certification audit cycles (SOC2-equivalent) that better engineers or agents cannot shorten |
| Large-codebase indexing/context management | Medium / Medium | 2-4 months for reasonable RAG-style indexing; CLI context windows are a partial substitute | Years of production tuning on retrieval quality across diverse real codebases |

You're right that a strong team with Cursor and Claude could approximate our interactive Tab and chat layer in about three months, our own competitive analysis says the same: that layer is the least defensible part of what we do, since Claude Code and Codex CLI are already functioning substitutes, built by the same labs whose models we resell. We won't pretend otherwise.

What a three-month build doesn't get you is the part your board and security team actually care about: SSO, audit trails, data residency, and SOC2-equivalent certification. That's a 12-24 month build even for a fully staffed platform team, because certification runs through an external audit cycle no amount of AI-assisted coding shortens. Meanwhile your engineers ship through an uncertified internal tool, which is itself the shadow-IT liability your security team wants eliminated.

Honest caveat: we haven't finished shipping that governance and API layer either, that's our own execution risk, not a finished advantage. But you're choosing between funding a team to rebuild an uncertified version of what we're building anyway, or paying a subscription while we absorb the certification risk once and amortize it across every customer. If we execute, that compounds in our favor every quarter we ship first.

**Part C: Riskiest Assumptions**

1. Enterprises will pay a premium for governed agentic coding as a distinct budget line, not absorb it into existing IDE or security spend. Must hold: VP Eng/CTO and Security buyers treat certification as decisive over incumbent Microsoft relationships. Credibility: low confidence, JTBD and Discovery flag this as attitudinal-only stated intent, not revealed behavior, a classic Say/Do gap risk.

2. Cursor ships a certified, versioned headless API and compliance layer within 12-24 months, ahead of Copilot Enterprise and before Anthropic/OpenAI natively bundle governance into their own CLI tools. Must hold: a team whose track record is consumer-grade UX design executes certification-heavy platform engineering, a different discipline, while its own model suppliers don't beat it there. Credibility: unproven; no evidence in this analysis of enterprise compliance execution capability.

3. Bottom-up individual adoption converts into durable multi-year enterprise contracts rather than enterprises centralizing around Copilot Enterprise or CLI tools directly. Must hold: 15%+ Pro-to-Enterprise conversion (Discovery threshold); centralized procurement survives individual developers expensing CLI tools directly, which the ICP module flags as already weakening. Credibility: land motion is proven, expand motion is not.

Overall, Anysphere's leadership has proven product-design execution (validated Individual Engineer PMF) but unproven enterprise-compliance execution, the exact skill this thesis now depends on. The structural exposure is unusual: Cursor's core suppliers, Anthropic and OpenAI, are also its most credible disintermediating competitors, a supplier-competitor conflict with no clean historical parallel in enterprise software.
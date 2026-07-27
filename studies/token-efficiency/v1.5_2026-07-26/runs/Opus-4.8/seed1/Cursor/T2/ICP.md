**ICP Definition**

The ideal target organization is a cloud-tolerant commercial software company with 50–2,000 engineers, post-Series B through public, headquartered in North America, Western Europe, or developer-dense Asia (India, Singapore). Engineering-led culture, modern stack (TypeScript, Python, Go), already paying for at least one AI coding tool, and not subject to air-gap or data-residency mandates that forbid third-party model calls.

**Trigger events:** a developer-productivity mandate from the CTO; bottoms-up Cursor adoption hitting a procurement/security review threshold; a Copilot renewal coming up for re-evaluation; a hiring freeze forcing "do more with fewer engineers"; or a security team demanding SSO, audit logs, and a no-train data agreement that the free tier cannot satisfy.

**Budget holder:** the VP Engineering or CTO controls the seat budget; Security/IT must clear data-handling; Procurement negotiates at enterprise scale. The line item ("AI coding tools") already exists, so this is budget reallocation, not net-new category creation.

**Personas Table**

| Persona (Role, Buy Influence) | Key Jobs & Pain Points | Cursor Fit (1-5) |
|---|---|---|
| VP Eng / CTO (Buying Office, H) | Raise output per engineer, justify spend, ensure security/SSO. Pain: tool sprawl, unproven ROI, model-cost unpredictability. | 4 - core budget holder; needs enterprise admin proof to fund at scale |
| Staff/Senior Engineer (Key User, H) | Ship features faster, navigate large codebases, refactor multi-file. Pain: context limits, hallucinated edits, review burden. | 5 - this is Cursor's strongest, viral core-user fit |
| Eng Manager / Team Lead (Key User + influence, M) | Standardize tooling, onboard juniors faster, measure velocity. Pain: inconsistent adoption, no usage visibility. | 4 - strong, but wants team analytics Cursor is still maturing |
| Security / Platform Eng (Buying Office gate, M) | Approve data flows, enforce no-train, audit access. Pain: third-party model calls, code exfiltration risk. | 2 - friction point; air-gap/regulated needs block Cursor |
| Agentic Tool Builder / Integration Eng (Agentic User, M, rising) | Wire Cursor CLI/background agents into CI, automate repetitive PRs. Pain: thin programmatic surface vs first-party CLIs. | 3 - emerging; CLI exists but competes with Claude Code/Codex CLI |

**Agentic Tool Builder relevance (12 months):** rising fast. As background agents and CI-embedded automation grow, the buyer shifts from "editor seats" toward "agent-task spend." Cursor's CLI/background-agent layer must mature here or model-provider first-party CLIs (Claude Code, Codex, Gemini CLI) capture this persona, eroding the IDE moat from below. Medium confidence; based on knowledge to early 2026, not re-verified.

**Who Are We Missing?**

The internal lens likely over-indexes on the prosumer/individual developer where Cursor already wins, and under-weights the gatekeepers who decide enterprise expansion: Security and Procurement, who can block adoption even when developers love the product. Two overlooked segments: (1) regulated/air-gapped buyers (defense, finance, healthcare) who need on-prem or BYO-model, a segment Cursor currently forfeits but that carries high deal sizes; (2) non-engineering "builders" (data scientists, PMs writing scripts) expanding the seat pool beyond traditional developers. The biggest risk: bottoms-up love does not guarantee top-down funding if the enterprise-vs-prosumer revenue split (flagged unknown in prior modules) skews prosumer, the highest-budget personas above remain aspirational rather than proven.

**Sources**
- Jobs To Be Done (persona jobs and pain framing): https://hbr.org/2016/09/know-your-customers-jobs-to-be-done
- When Code Gets Cheap, What Comes After SaaS? (Sean O'Neill) - shift from seat to agent-task spend: https://www.linkedin.com/pulse/when-code-gets-cheap-what-comes-after-saas-sean-o-neill-kfsve/
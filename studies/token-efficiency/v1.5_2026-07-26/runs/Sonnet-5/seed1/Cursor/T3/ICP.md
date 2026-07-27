**ICP Definition**

Ideal target: mid-to-large digital-native engineering organizations (200-5,000+ engineers) in tech, fintech, and financial services, primarily North America/Europe, cloud-tolerant (not air-gapped), already on VS Code-compatible tooling, with an existing GitHub Copilot or similar AI-coding budget line to displace rather than a new category to create. Secondary ICP: high-growth startups/scale-ups (Seed-Series C) with lean eng teams and low procurement friction.

Trigger events: renewal of an incumbent Copilot/JetBrains AI contract; a security incident or compliance push (SOC 2, FedRAMP) triggering tool consolidation; a hiring surge or reorg elevating an internal champion; measurable productivity complaints about existing autocomplete-only tools versus agentic workflows peers are adopting.

Budget holder: VP Engineering or CTO for startups/scale-ups (fast, informal approval); joint CTO plus CISO/Procurement sign-off for enterprise and regulated accounts, where security review gates the deal.

**Personas Table**

| Persona (Role, Buy Influence H/M/L) | Key Jobs & Pain Points | Cursor Fit (1-5) |
|---|---|---|
| CTO/VP Engineering, Enterprise & Regulated (Buying Office, H) | Justify tool spend against Copilot's bundled Microsoft pricing; prove productivity ROI; manage vendor/model-risk exposure | 3 - strong product fit, weakest on procurement/compliance maturity vs. Microsoft |
| CISO/Security & Procurement Lead, Enterprise & Regulated (Buying Office, H) | Data residency, SOC 2/FedRAMP, model-provider dependency risk (Cursor routes to OpenAI/Anthropic) | 2 - unresolved certification gaps are the primary blocker per Initial Framing |
| Engineering Manager/Team Lead, Startup & Scale-up (Buying Office/Key User, M) | Ship faster with small teams; low-friction self-serve procurement; needs visible team-wide productivity lift | 5 - PLG motion and fast iteration loop are Cursor's core strength |
| Individual Software Developer/IC (Key User, L-M) | Daily coding velocity, autocomplete/chat/agent quality, tool trust and control | 5 - Tab, Cmd+K, and Agent mode directly target this workflow |
| Platform/DevOps Engineer (Agentic/Integration, M) | CI/CD integration, SSO/SCIM, API-driven policy control across the org's toolchain | 3 - improving but less mature than GitHub's native platform integration |
| Agentic Tool Builder (Emerging, M) | Composing Cursor's Agent mode into custom internal workflows (auto-PR review, test generation pipelines) | 3 - directionally aligned but nascent; likely a distinct budget conversation within 12 months as agent-orchestration spend separates from per-seat licensing |

**Who Are We Missing?**

The persona set assumes engineering leadership is the primary buyer, but as agentic coding shifts output from "lines written" to "tasks completed," Finance/Ops leaders evaluating headcount-versus-tool tradeoffs may become co-decision-makers, a buyer Cursor's PLG motion is not built to reach. Open-source maintainers and technical educators are also absent; they shape developer mindshare disproportionately to their spend and warrant a distinct (non-revenue) engagement motion. Finally, the Agentic Tool Builder persona is treated here as emerging, but if agent-to-agent coding workflows mature faster than the 12-month window, this persona could become a primary buying office in its own right, purchasing orchestration capacity rather than developer seats, a scenario the current TAM/SAM framing does not yet price in.
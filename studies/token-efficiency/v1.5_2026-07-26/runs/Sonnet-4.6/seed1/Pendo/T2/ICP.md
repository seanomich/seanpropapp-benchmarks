**ICP Definition**

Ideal target: B2B software company or tech-enabled enterprise shipping software continuously, with 100-500+ engineers and 50+ product staff. North America primary, Western Europe secondary. SaaS, fintech, healthtech, and e-commerce platforms dominate both companies' install bases.

Trigger events: engineering team scaling past 50 engineers (ad-hoc flag management breaks), a production incident caused by an uncontrolled release, post-IPO audit and change-control requirements, or a platform re-architecture requiring a new governance layer.

Budget holder: VP Engineering or CTO for LaunchDarkly (feature management procurement); VP Product or CPO for Pendo (product analytics). Cross-sell to a unified platform requires alignment across two separate procurement lines - the central deal risk identified in the TAM analysis.

**Personas Table**

| Persona (Role, Buy Influence) | Key Jobs and Pain Points | Platform Fit (1-5) |
|---|---|---|
| VP Engineering (Buying Office, H) | Controls release cadence and reliability; needs audit trail, targeting, and kill switches at scale. Budget $100-300K/yr per TAM. | 5 - LaunchDarkly's core buyer; combined platform closes the analytics feedback loop |
| VP Product / CPO (Buying Office, H) | Owns roadmap outcomes; needs usage data and experimentation to prioritize. Budget $25-150K/yr per TAM. | 4 - Pendo's core buyer; LaunchDarkly adds controlled rollout capability to the existing workflow |
| Staff / Principal Engineer (Key User, M) | Implements and maintains flags in production code; needs SDK reliability, low-latency evaluation, and clean targeting rules. | 4 - directly dependent on LaunchDarkly flag delivery performance; SDK quality is a retention driver |
| Product Manager (Key User, M) | Designs and interprets experiments; needs clear metrics, low-friction A/B setup, and in-product feedback. | 4 - Pendo analytics strong; LaunchDarkly experiment module adds controlled rollout to PM workflow |
| DevOps / Platform Engineer (Key User, L) | Integrates flags into CI/CD pipeline; needs Terraform, API-first config, and audit logs for compliance reviews. | 3 - tooling fit strong; procurement influence is low, operates as an implementer not a sponsor |
| Agentic Tool Builder / AI Engineer (Agentic, M) | Gates LLM feature rollouts programmatically; needs flag evaluation hooks inside inference pipelines and model version control. | 4 - LaunchDarkly's API-first SDK maps well to AI deployment governance; emerging but high-growth persona |

**Who Are We Missing?**

The internal model assumes a two-buyer (Product and Engineering) dynamic. Two underweighted segments: (1) Platform/Infrastructure teams in large enterprises that evaluate and own the developer tooling stack centrally - higher organizational influence than individual VPs and a single procurement point for both products. (2) ML/Data engineers rolling out model updates who need feature flags as a deployment control layer - neither company currently markets to this persona directly, but it represents a natural fit and a defensible new vector for the combined entity.

**Agentic Tool Builder relevance (12-month horizon):** High. AI teams shipping foundation model features already use feature flags to gate LLM prompts, manage model versions, and roll back inference changes without redeployment. LaunchDarkly's SDK-first architecture supports this use case today. Active marketing to this persona within 12 months could establish the combined platform as the default governance layer for AI feature delivery.

**Sources**

- [LaunchDarkly product documentation and SDK reference](https://docs.launchdarkly.com) - API-first architecture and SDK capabilities informing Agentic persona assessment
- [Pendo platform overview](https://www.pendo.io/product/) - buyer persona and use case reference
- TAM analysis (Prompt 2, this session) - segment spend pools and deal size ranges used to order personas by budget significance
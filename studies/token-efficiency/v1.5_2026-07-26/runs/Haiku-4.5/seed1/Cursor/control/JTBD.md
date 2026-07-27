**Selected Personas for JTBD Analysis**

The five personas below span the revenue hierarchy and adoption timeline: Engineering Manager and Director represent purchasing power and beachhead; Senior Individual Developer drives adoption and product-market fit; Platform/DevOps Engineer represents emerging scaling needs; CTO/VP represents future enterprise expansion.

1. **Engineering Manager, Small Team** (Buying Office): Primary beachhead, $3k–8k budget, uses product directly.
2. **Engineering Director, Mid-Market** (Buying Office): Secondary target, $8k–50k budget, compliance authority.
3. **Senior Individual Developer** (User): Highest product-market fit; drives community adoption.
4. **Platform / DevOps Engineer** (Integration User): CI/CD and infrastructure automation; currently underserved.
5. **CTO / VP Engineering, Enterprise** (Buying Office): 3–5 year expansion thesis, $100k–500k budget.

| Persona | Primary JTBD | Emotional/Social JTBD | Current Workaround | Switching Trigger |
|---------|---------|---------|---------|---------|
| **Engineering Manager, Small Team** | When standardizing tools for 5-15 engineers, I want a single AI IDE improving velocity without compliance burden, so I can justify spending and ship faster. | Forward-thinking pragmatist, not reckless. Anxious about vendor lock-in and price hikes. | VSCode + GitHub Copilot (free/included) or ChatGPT in browser tab. | Measurable velocity gains (20%+), <$100/engineer/year, basic security, team collaboration roadmap. |
| **Engineering Director, Mid-Market** | When managing 50-200 engineers needing standardization and compliance, I want to measure ROI, negotiate volume pricing, and partner on security/audit, so I can justify capital to CFO and manage risk. | Risk-aware disciplined leader, not reckless. Anxious about security gaps and compliance exposure. | GitHub Copilot via Enterprise contract or fragmented team choices. | SOC2, centralized billing, GitHub Enterprise integration, 12+ month procurement willingness. |
| **Senior Individual Developer** | When writing code all day and exploring new models, I want fast IDE support for multiple AI models without lock-in, so I can maximize productivity and maintain autonomy. | Skilled cutting-edge community member, not locked-in. Anxious about vendor control and autonomy loss. | VSCode + Copilot, JetBrains + AI plugin, or local LLMs via CLI. | Sub-500ms latency, multi-model support (Claude, GPT, Gemini), visible product momentum. |
| **Platform / DevOps Engineer** | When automating developer workflows and integrating tools into CI/CD, I want API/CLI to trigger code generation and quality gates programmatically, so I can scale developer experience without manual UI. | Infrastructure builder, not plumber. Anxious about non-automatable tools and API instability. | Custom integrations via GitHub Actions, direct model APIs, manual scripting. | Mature API/CLI, programmatic code generation, no rate-limit surprises, clear SLAs. |
| **CTO / VP Engineering, Enterprise** | When driving experience across 500+ engineers and multiple products, I want volume pricing, cloud/security integration, and enterprise-savvy vendors, so I can scale adoption and reduce fragmentation. | Strategic risk-aware executive, not fragmented. Anxious about tool fragmentation and model lock-in. | Negotiated GitHub Copilot via Enterprise, heterogeneous IDE mix. | Enterprise GTM, SOC2/FedRAMP, volume licensing, dedicated support, clear data handling. |

**Agentic / Integration Note**

The Platform/DevOps Engineer reveals a critical gap: Cursor has no mature API or CLI for programmatic code generation. Without this, Cursor remains a developer tool, not an organization platform. A competitor with stable REST API and CLI early will capture infrastructure automation and ease team-to-enterprise scaling.

**Critical Assessment**

Cursor excels at the Senior Individual Developer's JTBD but misaligns with its stated beachhead and economic center of gravity. The Engineering Manager needs team collaboration features (not yet built); Directors and CTOs need compliance, volume licensing, and vendor maturity (not available). While developers state they value model flexibility and control, revealed behavior shows convenience often wins: Copilot's GitHub integration dominates despite lock-in concerns. Price elasticity is real; if Copilot's free tier becomes feature-complete, Cursor's $20/month willingness-to-pay may erode. Cursor solves a secondary concern (UX and speed) while primary JOBs for larger deals (team collaboration, compliance, scale) remain unmet. The company must choose between investing in enterprise JOBs (significant engineering) or doubling down on viral adoption with higher margins and churn risk when Copilot parity closes. An investor should clarify this strategic choice, as the current product roadmap cannot serve both.

**Sources**

- Ideal Customer Profile (prior module): ICP definition, persona fit assessments, market segmentation
- Jobs To Be Done framework: Clayton Christensen, https://hbr.org/2016/09/know-your-customers-jobs-to-be-done
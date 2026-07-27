Hamilton Helmer's 7 Powers framework identifies seven structurally distinct sources of durable competitive advantage, Scale Economics, Network Effects, Counter-Positioning, Switching Costs, Branding, Cornered Resource, and Process Power, that allow a business to sustain returns above its cost of capital over time (7 Powers).

**PART A - Helmer's 7 Powers Assessment**

Cursor currently has two Powers scoring at or above 3: Cornered Resource (proprietary edit-data training the Tab completion model) and Switching Costs (standardized team workflows and indexed-codebase lock-in in larger organizations). Neither is dominant. Cornered Resource carries a durability risk from Microsoft's far larger Copilot install base, which could eventually out-scale Cursor's data flywheel, and Switching Costs face erosion as the Code Cost Curve makes rearchitecture progressively cheaper. Two real, moderate Powers can sustain above-normal returns near-term; they do not yet guarantee it through a 3-5 year hold.

| Power | Score (1-5) | Trend | Assessment |
|---|---|---|---|
| Cornered Resource | **3** | ↑ | Proprietary Tab model trained on real edit data at scale is the clearest structural advantage identified in Competitive Landscape as "hard to replicate." Strengthens as usage compounds, but Copilot's larger install base could eventually out-scale this data moat (Value Stack). |
| Switching Costs | **3** | ↓ | Activity Moat: standardized team workflows and codebase indexing create real friction in 500+ engineer orgs (Value Stack). Weakening because these costs stem from workflow habit more than data lock-in, and Code Cost Curve dynamics make rearchitecture cheaper each year. |
| Network Effects | **2** | ↑ | Cross-client edit data improves the Tab model as usage grows, a genuine but indirect network effect, not a multi-sided marketplace dynamic. No evidence of community or ecosystem effects. Strengthens slowly as the user base scales (Value Stack). |
| Branding | **2** | ↑ | Strong prosumer/developer trust and PLG pull (ICP, Customer Quotes), but Security/IT Compliance Lead fit scores only 2/5 (ICP), meaning branding has not yet earned a "bet your compliance on this vendor" premium. Strengthening among developers, unproven in enterprise. |
| Scale Economics | **1** | ↓ | No evidenced cost-to-serve or go-to-market scale advantage; inference cost scales with usage rather than compressing per-unit. Engineering scale economies are actively eroding as AI lowers the cost to build software generally (Value Stack, Code Cost Curve). |
| Counter-Positioning | **1** | → | No business model exists that Microsoft or Anthropic/OpenAI cannot adopt without cannibalizing revenue; Copilot bundling and first-party agentic tools (Claude Code, Codex CLI) layer onto existing revenue at no strategic cost to those suppliers (Competitive Landscape). |
| Process Power | **1** | ↑ | Enterprise trust layer (SOC2/FedRAMP-equivalent, audit trails, VPC) is largely unbuilt per Gap Analysis MSP scope. Absent today; strengthens only if the 12-18 month SSO and zero-retention roadmap ships and survives real Security-lead scrutiny. |

**PART B - DIY and Agentic Replication Risk (Digital value chain)**

| Capability | DIY Risk (Team+AI / Agents Only) | Time & Quality vs. Cursor | What They'd Miss |
|---|---|---|---|
| Chat/autocomplete wrapper | High / High | 2-4 months; near-parity for basic completion | Proprietary low-latency Tab model tuned on real edit telemetry |
| Multi-file agentic editing | Medium / Medium | 6-12 months; partial quality on real refactors | Codebase-indexing performance tuned across millions of production repos |
| Enterprise trust/compliance layer | Low / Low | 12-24+ months, contingent on certification bodies | SOC2/FedRAMP timelines, contractual zero-retention terms with model vendors, audit governance |
| IDE-native UX and workflow polish | Low-Medium / Low | 12-18 months of iteration | Years of accumulated UX refinement and developer trust |

Yes, your team could stand up a VS Code extension calling Claude or GPT in three months, that is genuinely true, and it is also the part of this market getting cheapest fastest. Competitive Landscape rates that wrapper layer Medium DIY risk precisely because it is thin, API-calling logic. But a working prototype is not a quality substitute: the gap is in the proprietary Tab completion model trained on real edit outcomes at scale, and in codebase-indexing performance tuned across millions of repos, neither of which your team will prioritize as a side project once the demo works.

The honest comparison is not build-cost versus subscription-cost, it is the fully-loaded cost of an ongoing ML infrastructure commitment, model evaluation, latency tuning, security hardening, versus a fraction of one engineer's salary per seat. Your 5-15 engineers building and maintaining this indefinitely is a worse capital allocation than shipping your actual product, and the moment you stop iterating, the gap to Cursor's edit-data flywheel widens rather than closes.

**PART C - Riskiest Assumptions**

**1. Enterprise trust layer converts Security/IT gatekeepers within 12-18 months.** Must be true: SSO, zero-retention, and VPC ship on roadmap and hold up under direct Security-lead scrutiny, ahead of Copilot's bundling advantage capping growth. Credibility: Anysphere's funding (Thrive, a16z, Accel) provides runway, but no disclosed security certifications or enterprise-trust hires exist yet (Gap Analysis); execution here is unproven, not disproven.

**2. Anthropic/OpenAI continue non-discriminatory API access.** Must be true: no material pricing or access divergence favoring their own first-party tools (Claude Code, Codex CLI). Credibility: this sits largely outside Cursor's control; the structural conflict of interest (supplier as competitor) is the single biggest defensibility question raised across Competitive Landscape and Value Stack, and leadership cannot fully mitigate it through execution alone.

**3. Bottom-up PLG adoption escalates into enterprise ACV rather than stalling at team level.** Must be true: the VP Eng/CTO escalation trigger fires reliably once Security review is required, evidence for this remains attitudinal, not behavioral (JTBD). Credibility: the team has proven PLG execution and product-quality wins in head-to-head bake-offs (Competitive Landscape); whether the same team can execute an enterprise/compliance sales motion is a different, unproven muscle.

For Cursor to "succeed," not merely survive, over 3-5 years, it needs enterprise ACV built on the trust layer, not PLG growth alone: PLG-only growth without durable Powers compresses exit multiples regardless of top-line momentum.

Sources:
- 7 Powers: https://7powers.com - framework applied throughout Part A.
- When Code Gets Cheap, What Comes After SaaS?: https://www.linkedin.com/pulse/when-code-gets-cheap-what-comes-after-saas-sean-o-neill-kfsve/ - Code Cost Curve framing applied to Switching Costs, Scale Economics, and Part B DIY timelines.
- Build vs Buy: https://www.linkedin.com/pulse/build-vs-buy-make-beer-taste-better-sean-o-neill/ - informs the CIO pitch's build-cost framing in Part B.
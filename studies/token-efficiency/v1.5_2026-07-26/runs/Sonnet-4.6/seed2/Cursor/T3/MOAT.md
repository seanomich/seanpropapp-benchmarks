Hamilton Helmer's 7 Powers identifies seven sources of durable competitive advantage enabling businesses to sustain above-normal returns over time (see [7 Powers](https://7powers.com/)).

**Overall Defensibility Read**

Cursor holds zero Powers at 3 or above. Every potential structural advantage - switching costs, network effects, data moats - is conditional on architectural gates that have not shipped: stateful org-specific indexing and private VPC deployment. Today Cursor is a high-quality focused application competing on UX and model integration in a market where both are replicating rapidly. The 18-month gate closure window is not a roadmap ambition; it is a defensibility deadline.

| Power | Score (1-5) | Trend | Assessment |
|---|---|---|---|
| Counter-Positioning | **2** | → | Microsoft faces a mild conflict deploying Cursor's aggressive AI-first UX without destabilizing the VS Code extensions ecosystem. However, Copilot Enterprise proves incumbents can compete directly. The cannibalization constraint is real but insufficient to structurally block hyperscalers from the market. |
| Switching Costs | **2** | ↑ | Stateless per-session architecture means switching cost is near zero today. The Activity Moat (workflow habits, agent-mode muscle memory) is real but shallow; a developer migrates to Windsurf in an afternoon. Stateful org-specific indexing (18-month gate) is the only path to durable switching costs. |
| Scale Economics | **2** | ↓ | PLG motion and est $100M+ ARR provide a go-to-market scale edge via low CAC. However, model inference COGS (est 20-40%) scales with usage, not against it, and all competitors access identical API pricing. The Code Cost Curve erodes any engineering-side scale advantage continuously. |
| Branding | **2** | → | Genuine brand resonance with Sr/Staff developers (ICP fit 5/5); agent-mode "aha moment" is word-of-mouth durable. Does not translate to enterprise procurement trust without compliance certification. "Would you bet your compliance posture on this vendor?" remains unanswerable in current product state. |
| Network Effects | **1** | ↑ | No cross-client data effects exist. Stateless indexing means each session is isolated; no org-level code graph compounds from team usage. The network effect thesis is entirely conditional on stateful indexing shipping and accumulating sufficient team-session depth to create meaningful same-side effects. |
| Cornered Resource | **1** | ↓ | No proprietary dataset, exclusive model partnership, or regulatory license. OpenAI's Windsurf acquisition (2025) converts a primary supplier into a structural competitor. The Proprietary Data Moat thesis requires 18+ months of cohort accumulation; it does not exist today and is directionally weakening. |
| Process Power | **1** | ↑ | No SOC 2 Type II, private VPC, audit logs, or signed DPA at enterprise scale. Tabnine holds the Complexity and Accountability Moats in regulated enterprise today. Compliance certification requires 9-12 months of legal and audit cycles entirely independent of engineering execution. |

**Part B - DIY and Agentic Risks**

| Capability | DIY Risk (Team+AI / Agents) | Time to Parity | What They'd Miss |
|---|---|---|---|
| Whole-codebase context | Medium / Low | 12-18 mo | Multi-model routing and 3 years of production-debugged failure modes across real codebases |
| Agent-mode multi-file editing | Medium / Medium | 18-24 mo | Context coherence across 40+ files; agents hallucinate on complex cross-service refactors |
| VS Code UX and keybinding layer | Low / N/A | 6-12 mo | Developer adoption flywheel; switching cost is UX muscle memory, not architecture |
| Org code graph (roadmap only) | Not yet replicable | N/A | Requires Cursor to ship it first; DIY cannot build a substitute that does not yet exist |

Your team can build a functional whole-codebase search prototype in 90 days. What they cannot build is the production reliability that comes from debugging agent-mode failures across thousands of real codebases at scale. Cursor has already resolved failure modes your team will discover - and lose engineering velocity to - over the next 18-24 months of internal operation.

The build is not a one-time investment. Model APIs change continuously, context window economics shift, and multi-model routing requires dedicated optimization as OpenAI, Anthropic, and Google reprice quarterly. Cursor's core engineering team manages that surface area full-time. Your team will manage it as a distraction from the product roadmap you actually need to ship to hit your delivery targets.

An internal build carries no SLA, no audit log, no signed DPA, and no vendor accountability. When your compliance team asks who is responsible if proprietary code surfaces in model training data, the answer from an internal build is "your company." Cursor's private VPC roadmap, when it ships, answers that question with a signed contract and a named vendor. Your internal build never can.

**Part C - Riskiest Assumptions**

1. CTOs will pay $40+/user/month at enterprise scale against Copilot bundled at near-zero M365 marginal cost. What must be true: stateful indexing and private VPC ship before M365 bundling locks Copilot into enterprise IT departments as the zero-friction default. Credibility: est $100M+ ARR proves individual and SMB WTP; CTO WTP at $500K+ contract scale is the central unvalidated assumption in the $9B valuation thesis.

2. Persistent org-specific indexing ships within 18 months without destroying gross margin. What must be true: Cursor solves enterprise-scale storage and retrieval (millions of lines, concurrent teams, multi-repo) without inference and storage COGS becoming structurally unfavorable at scale. Credibility: technically feasible; Gap Analysis flags XL engineering effort with no public evidence of resolution or cost modeling.

3. OpenAI does not restrict, degrade, or preferentially price Cursor's API access following the Windsurf acquisition. What must be true: OpenAI maintains arms-length API pricing for direct competitors indefinitely, or Cursor achieves full model diversification to Anthropic and Google at equivalent quality and margin. Credibility: low. The commercial incentive to preference Windsurf is structural, explicit, and already in motion; treating this as neutral is not defensible.

**Sources**

Framework:
- [Hamilton Helmer's 7 Powers](https://7powers.com/) - primary defensibility scoring framework

Methodology:
- [When Code Gets Cheap, What Comes After SaaS?](https://www.linkedin.com/pulse/when-code-gets-cheap-what-comes-after-saas-sean-o-neill-kfsve/) - Code Cost Curve, Value Stack, and moat disruption framing applied to Scale Economics and Switching Costs scoring
- [Build vs Buy](https://www.linkedin.com/pulse/build-vs-buy-make-beer-taste-better-sean-o-neill/) - DIY threat calibration and CIO rebuttal framing

Prior modules informing all scores: Initial Framing, Competitive Landscape, Value Stack, Gap Analysis, JTBD
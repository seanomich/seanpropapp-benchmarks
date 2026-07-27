**ICP Definition**

**Target organization:** Cloud-native software teams in NA and Western Europe, building on modern stacks (VS Code-compatible, polyglot, JavaScript/TypeScript/Python-heavy). Sweet spot is the startup-to-scale-up and digital-native mid-market band (est 20–2,000 engineers) from the TAM analysis, where dev velocity is a board-level priority and procurement friction is low. Maturity: post product-market-fit companies scaling headcount, plus AI-forward enterprise pockets that tolerate cloud inference. Not the ICP: air-gapped, on-prem-mandated, regulated workloads (defense, much of banking).

**Trigger events:** (1) Engineering-headcount freeze with rising output expectations (do more with the same team); (2) competitor or peer shipping visibly faster post-AI-tooling adoption; (3) annual dev-tool budget cycle; (4) bottom-up prosumer sprawl forcing IT to standardize and govern shadow Cursor usage; (5) a foundation-model capability jump that resets velocity expectations.

**Budget holder:** VP Engineering / Head of Platform / CTO for team-and-up deals; individual credit card for prosumers. Enterprise adds CISO/security as a gating co-signer, not the funder.

**Personas Table**

| Persona (Role, Buy Influence H/M/L) | Key Jobs & Pain Points | Cursor Fit (1-5) |
|---|---|---|
| VP Eng / CTO, scale-up (Buying Office, H) | Raise output per engineer without headcount; defensible velocity. Pain: tool sprawl, unclear ROI, vendor lock-in to Microsoft | 5 - core budget holder; velocity story sells bottom-up then expands |
| Senior/Staff Engineer, daily user (Key User, H) | Ship features, navigate large codebases, cut boilerplate. Pain: context-switching, shallow autocomplete, weak codebase awareness | 5 - direct daily value; codebase-aware agent is the wedge |
| Platform/DevEx Lead (Key User + influencer, M) | Standardize tooling, govern usage, integrate CI/CD. Pain: managing rogue adoption, measuring impact | 4 - strong fit once admin/governance matures; gap vs enterprise needs |
| CISO / Security & Compliance (Buying Office gate, M) | Protect code/IP, data residency, SOC2. Pain: cloud inference exposure, no on-prem option | 2 - friction point; weak fit for regulated/air-gapped until self-hosting |
| Agentic Tool Builder / Integration Engineer (Agentic, M, rising) | Wire Cursor agents into pipelines, build internal agent workflows via APIs/CLI | 3 - emerging; fit rises fast if Cursor exposes robust programmatic surface |
| Prosumer / indie dev (Key User, L individually, H in aggregate) | Build fast, learn, side-projects. Pain: cost sensitivity, churn to free model-provider CLIs | 4 - acquisition engine, but low ARPU and elastic to free alternatives |

**Agentic Tool Builder (12-month view):** Highly relevant and rising. As Claude Code, OpenAI Codex CLI, and Gemini push agent-as-API, the buyer increasingly wants to embed coding agents into internal workflows, not just an editor. Within 12 months this persona shifts from niche to a strategic battleground; Cursor's defensibility partly depends on whether it becomes the orchestration layer or is bypassed by model-provider CLIs.

**Who Are We Missing?**

Three blind spots. (1) **Engineering-manager / FinOps buyer:** as usage-based inference costs scale, whoever owns the cloud-cost line becomes a hostile or gating persona, not assumed in seat-based ICP. (2) **Non-VS-Code and JetBrains-loyal shops:** a large engineer population excluded by the editor-fork bet. (3) **The model provider as competitor-for-budget:** Anthropic/OpenAI sell coding agents into the same VP Eng wallet, so this is buying-office adjacency contested, not greenfield. The riskiest narrow assumption is that the daily-user love translates to durable enterprise budget; CISO friction and FinOps scrutiny can stall conversion even where developers are evangelists.

Sources
- Jobs To Be Done: https://hbr.org/2016/09/know-your-customers-jobs-to-be-done - persona jobs/pain framing
- Build vs Buy (Sean O'Neill): https://www.linkedin.com/pulse/build-vs-buy-make-beer-taste-better-sean-o-neill/ - DIY/agentic-builder threat to the integration persona
- Prior modules: Market Sizing & TAM, Initial Framing - segment budget significance and B2B/Digital classification
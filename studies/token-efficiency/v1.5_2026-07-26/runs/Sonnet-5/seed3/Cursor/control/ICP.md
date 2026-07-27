**ICP Definition**

Ideal target: cloud-native software companies with 50-2,000+ engineers, VS Code-compatible tooling stacks, and no hard air-gap/on-prem mandate; concentrated in North America and Europe, expanding into APAC. Maturity ranges from funded startups (Series B+) through public enterprises with modernized codebases.

Trigger events: a competitive productivity mandate after a rival or portfolio company publicizes AI-coding gains; a GitHub Copilot Enterprise renewal creating a bake-off; a new CTO/VP Engineering hire who used Cursor elsewhere; or a headcount-efficiency reorg (relevant: You Don't Need More Engineers, Sean O'Neill).

Budget holder: at startup/scale-up, the Engineering Manager or Head of Engineering typically owns and expenses tooling directly. At enterprise, budget sits with VP Engineering/CTO, but Security/IT and Procurement act as gatekeepers who can block or delay purchases (source-code exfiltration and model-training-on-code concerns are the most common objections).

**Personas Table**

| Persona (Role, Buy Influence H/M/L) | Key Jobs & Pain Points | Cursor Fit (1-5) |
|---|---|---|
| VP Engineering / CTO (Enterprise, H) - Buying Office | Owns eng productivity KPIs and Microsoft renewal decisions; pain: proving ROI, managing Copilot-bundling lock-in | 4 - strong once SSO/compliance land, capped by Microsoft bundling pressure |
| Engineering Manager / Team Lead (Startup/Scale-up, H) - Buying Office | Approves and expenses team tooling directly; pain: shipping velocity, fast onboarding | 5 - fastest sales cycle, least procurement friction, core beachhead |
| Individual Developer / IC (Prosumer, M) - Key User | Daily coding, debugging, refactoring; pain: context-switching, boilerplate, review load | 5 - self-serve signup drives PLG adoption before any budget conversation |
| Security / IT Compliance Lead (Regulated Enterprise, H) - Buying Office gatekeeper | Vets data residency, model-training opt-outs, SOC2/FedRAMP; pain: code leaving controlled environments | 2 - weak fit today; on-prem/air-gap gaps limit access to this segment |
| Platform / DevEx Engineer (Enterprise & Scale-up, M) - Key User | Standardizes tooling and IDE configs across teams | 4 - influences rollout decisions, extends adoption past early adopters |
| Agentic/Integration Developer (Cross-segment, M) - Agentic/Integration User | Builds CI-triggered agents, headless/background coding workflows via Cursor's CLI/API | 3 - emerging use case; API/background-agent surface still maturing vs. Claude Code, Codex CLI |

Agentic Tool Builder relevance (12 months): this persona becomes materially more important as Cursor's background agents and CLI let engineers script agentic workflows into CI/CD. Integration engineers building internal "agent factories," not just IDE users, will increasingly influence procurement, particularly where Claude Code and Codex CLI compete directly for that headless use case.

**Who Are We Missing?**

Two gaps stand out. First, Procurement/Finance in mid-market (200-500 dev) accounts is an under-modeled budget holder distinct from VP Engineering; as per-seat cost scales with headcount, Finance can block multi-year enterprise deals even after engineering champions buy in. Second, Data Science/ML engineers working primarily in Python/Jupyter notebooks are an adjacent segment with different workflow needs (notebook-centric, not multi-file repo editing) that this ICP implicitly excludes; if left unaddressed, this cedes share to JetBrains AI or notebook-native competitors.

Sources:
- You Don't Need More Engineers: https://www.linkedin.com/pulse/you-dont-need-more-engineers-better-strategic-bets-sean-o-neill-s0vze/ - used to frame the headcount-efficiency trigger event and buying-office rationale.
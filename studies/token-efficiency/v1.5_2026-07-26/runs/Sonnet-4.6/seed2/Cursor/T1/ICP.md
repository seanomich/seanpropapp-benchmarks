**ICP Definition**

Ideal target: Mid-market to enterprise software companies (50-500+ engineers), US and Western Europe, already on VS Code or JetBrains, with active cloud infrastructure (AWS/Azure/GCP). Technology-forward culture where developer experience is a competitive asset, not a cost center.

Trigger events: New CTO/VP Engineering hired with a tooling modernization mandate; peer firms publicly standardizing on AI IDEs; headcount freeze forcing productivity gains; board pressure to reduce time-to-feature without adding headcount.

Budget holder: VP Engineering or CTO controls tooling budget. IT/Security must co-approve at enterprise tier once SSO, audit logs, and data residency become gating requirements.

**Personas Table**

| Persona (Role, Buy Influence H/M/L) | Key Jobs & Pain Points | Cursor Fit (1-5) |
|---|---|---|
| CTO / VP Engineering, Enterprise (H) | Justify AI tooling ROI to board; manage vendor risk; enforce code privacy policy | 3 - Strong on product; enterprise procurement readiness (SSO, on-prem inference, audit) still maturing |
| IT / Security / Procurement, Enterprise (H) | Vet third-party AI data handling; enforce SSO and SLA; approve vendor contracts | 2 - Biggest conversion barrier; regulated buyers (fintech, healthcare) remain high-risk until on-prem inference ships |
| Engineering Manager / Team Lead, Mid-Market (M) | Ship faster with flat headcount; reduce PR review cycle; accelerate junior dev onboarding | 5 - Core use case; Composer and codebase chat directly address multi-file workflow pain at this tier |
| DevOps / Platform Engineer, Agentic/Integration (M) | Automate infra scripting; trigger AI coding agents inside CI/CD pipelines programmatically | 4 - Background Agent adds task execution; API surface still maturing for full pipeline orchestration |
| Individual Software Engineer, PLG (L) | Reduce context-switching; autocomplete complex logic; get unstuck on unfamiliar codebases | 5 - Confirmed beachhead; $240/yr willingness validated by $500M ARR via pure PLG motion |

**Agentic Tool Builder (12-Month Outlook)**

Within 12 months, expect a distinct internal "Agentic Tool Builder" persona: platform engineering teams embedding Background Agent into internal developer portals to automate migration tasks, test generation, and PR triage at scale. This persona pays for outcomes, not seats, and is an early signal that task-based or consumption pricing will need to sit alongside the current seat model.

**Who Are We Missing?**

Three gaps worth probing: (1) Developer Relations and Platform Advocacy leads inside large tech firms who could accelerate internal standardization top-down - currently invisible in a PLG motion that relies on bottoms-up adoption. (2) Regulated-sector engineering leads (fintech, defense, healthcare) representing the $3-4B enterprise TAM segment - structurally excluded today by data residency and on-prem inference gaps, addressable only with dedicated product investment. (3) Non-English developer communities (India, Brazil, Eastern Europe) excluded from the SAM calculation - significant volume at lower price points, accessible through regional pricing or channel partnerships. The ICP as currently executed skews heavily toward US/Western Europe individual and SMB buyers; the enterprise conversion story remains unconfirmed.

---

**Sources**

- Jobs To Be Done framework: https://hbr.org/2016/09/know-your-customers-jobs-to-be-done - applied to persona pain point framing
- Prior Module: Market Sizing and TAM segments used to sequence personas by budget significance
- Prior Module: Initial Framing (competitor map, pricing tiers, ARR baseline) used to calibrate Fit scores
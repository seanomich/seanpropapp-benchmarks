**ICP Definition**

Ideal organization: software engineering teams of 50-5,000 developers, primarily in tech, fintech, and SaaS companies, operating in the US, Western Europe, or ANZ, with VS Code as the dominant IDE and a mandate (board- or CTO-level) to improve engineering velocity. Organizationally mature enough to have a dedicated engineering productivity or developer experience function, but not so regulated that air-gapped infrastructure is required.

Trigger events that create urgency: a new CTO or VP Engineering with an explicit AI-first productivity mandate; a competitor shipping faster with a smaller team; GitHub Copilot adoption that disappointed relative to marketing claims; a board-level request for headcount efficiency metrics. The highest-conversion trigger observed in PLG tools is peer adoption - when three to five engineers on a team adopt individually, the economic pressure to standardize on a single enterprise contract becomes compelling.

Budget holder: VP Engineering or CTO for enterprise contracts. Engineering Managers and Directors approve team-level adoption in mid-market. Individual developers self-fund Pro ($20/month) and pull the enterprise conversation upward.

**Personas Table**

| Persona (Role, Buy Influence) | Key Jobs and Pain Points | Cursor Fit (1-5) |
|-------------------------------|--------------------------|------------------|
| VP Engineering / CTO (H - budget owner) | Reduce time-to-feature, justify headcount to board, standardize AI tooling safely; fears shadow IT and security incidents from ungoverned AI use | 4 - Business tier SSO and privacy mode address security; agentic output metrics support ROI narrative |
| Engineering Manager / Director (H - champion and approver) | Team velocity, PR review load, onboarding new engineers faster; frustrated by inconsistent Copilot quality on multi-file tasks | 5 - Composer/Agent mode directly addresses multi-file complexity that Copilot handles poorly |
| Senior Software Engineer (M - daily user, informal influencer) | Deep context switching cost, boilerplate fatigue, understanding unfamiliar codebases quickly; values speed without losing control of code quality | 5 - Codebase-aware autocomplete and Cmd+K generation are core daily-use differentiators |
| Staff / Principal Engineer (M - standards setter) | Defining team-wide AI coding standards, evaluating tool quality rigorously, worried about hallucinated logic in critical paths | 3 - Strong on productivity; principal engineers remain skeptical of agentic correctness at high autonomy levels |
| DevOps / Platform Engineer (L - integration gatekeeper) | Embedding AI tooling in CI/CD, managing seat licensing centrally, enforcing policy compliance at scale | 3 - API and admin controls exist but are early-stage; enterprise platform integration story is still maturing |
| AI / Agentic Software Engineer (M - emerging power user) | Building AI-adjacent or agentic products; needs to navigate large, interconnected codebases rapidly | 5 - Multi-file agent mode and semantic codebase search are disproportionately valuable for this use case |

**Agentic Tool Builder Relevance (12 months):** Engineers building agentic systems (LLM pipelines, autonomous workflows, multi-model orchestration) are a fast-growing cohort. Their codebases are large, interdependent, and change rapidly - exactly the context where Cursor's semantic search and Agent mode create the most leverage. This persona warrants a dedicated GTM track within 12 months.

**Who Are We Missing?**

The internal hypothesis overweights individual senior engineers and underweights two segments. First, junior and mid-level engineers are numerically the largest developer cohort and show high willingness-to-pay for AI assistance (the productivity delta is largest for them), yet Cursor's marketing skews toward expert framing. Second, non-engineer technical roles - data scientists, ML engineers, and analytics engineers - use Python-heavy workflows and represent an adjacent, underpenetrated segment with high ARPU potential. If Cursor's persona model stays narrowly focused on senior software engineers, it risks ceding the broader technical knowledge worker segment to incumbents with wider distribution.

**Sources**

- [Stack Overflow Developer Survey 2024](https://survey.stackoverflow.co/2024/) - developer role distribution, IDE preferences
- [When Code Gets Cheap, What Comes After SaaS? - Sean O'Neill](https://www.linkedin.com/pulse/when-code-gets-cheap-what-comes-after-saas-sean-o-neill-kfsve/) - ICP implications of commoditizing AI inference on buyer segmentation
- GitHub Copilot enterprise adoption and developer count: Microsoft FY2024 earnings commentary
- Cursor Business tier features: cursor.com/pricing (marketing content; cross-referenced against independent developer reviews on Reddit and Hacker News)
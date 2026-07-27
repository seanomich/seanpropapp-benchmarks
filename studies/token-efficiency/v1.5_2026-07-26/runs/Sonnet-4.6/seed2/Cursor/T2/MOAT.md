Hamilton Helmer's 7 Powers is a strategic model identifying seven sources of durable competitive advantage that enable businesses to sustain above-normal returns over time (see [7 Powers](https://7powers.com/)).

**Part A - Helmer's 7 Powers Assessment**

**Overall Defensibility Read**

Cursor has one Power at 3 or above: Counter-Positioning. Microsoft and GitHub cannot rebuild Copilot as AI-native without cannibalizing existing Copilot ARR and rewriting their VS Code integration architecture from scratch, a genuine structural disincentive today. No other Power clears the 3 threshold; the multi-Power thesis depends entirely on executing the proprietary data flywheel before incumbents absorb the cannibalization cost and close the architecture gap.

| Power | Score (1-5) | Trend | Assessment |
|---|---|---|---|
| Counter-Positioning | **3** | ↓ | GitHub Copilot cannot go AI-native without cannibalizing est $400–600M Copilot ARR and rebuilding IDE integration from scratch. JetBrains faces the same cannibalization dilemma. Genuine but eroding: Microsoft is absorbing the pain incrementally, and the window narrows as incumbent tolerance grows. |
| Switching Costs | **2** | → | Workflow embedding (codebase index familiarity, team config, keyboard habits) creates friction. Windsurf and Continue.dev migrations take days, not months. No data-layer lock-in: no proprietary schema or audit history that cannot transfer. AI-lowered rearchitecture costs compress this further over 12–24 months. |
| Scale Economics | **2** | ↑ | Model inference is pass-through to Anthropic and OpenAI, capping gross margin at 40–55%. Scale advantage emerges only if usage trains proprietary models competitors cannot replicate. No evidence of differentiated data scale today. Conditional on flywheel execution; without it, scale brings cost pressure, not advantage. |
| Branding | **2** | ↑ | Strong developer brand in AI-native engineering communities. Does not translate to enterprise procurement trust yet. No published enterprise case study library comparable to GitHub's decade-long track record. Brand is a leading indicator requiring compliance depth to convert to pricing power. |
| Network Effects | **1** | ↑ | No direct network effects today. Indirect data effects from cross-client usage training better models are theoretically available but structurally unbuilt. Comparable to pre-plugin Figma: network effects require a platform layer Cursor has not yet constructed. Conditional on flywheel investment. |
| Cornered Resource | **1** | → | No proprietary dataset exclusive to Cursor. Anthropic and OpenAI supply all major AI coding tools. No regulatory licenses, no exclusive partnerships. Codebase indexing technology is replicable by any well-funded competitor. No structural resource lock. |
| Process Power | **1** | ↑ | SOC 2 Type II unconfirmed; HIPAA and FedRAMP absent. No mature enterprise compliance infrastructure. Complexity Moat and Accountability Moat are available to build via compliance and audit depth but remain unrealized. Conditional on buildout completing within 12–18 months. |

**Part B - Replication Risks (Digital)**

| Capability | DIY Risk (Team+AI / Agents Only) | Time vs. Cursor | What They'd Miss |
|---|---|---|---|
| Multi-file agentic editing | Medium / Low | 18–24 mo to quality parity | Regression avoidance tuned on developer intent; cross-file coherence at production scale |
| Codebase semantic search | Medium / Medium | 12–18 mo; vectorDB wirable | Ranking relevance trained on developer query patterns vs. generic embedding |
| Tab completion model | Low / Very Low | 24–36 mo; needs behavioral training data at scale | Intent model from millions of sessions; open models lack this behavioral signal |
| Privacy mode + admin controls | High / High | 3–6 mo; standard enterprise patterns | Speed advantage: Cursor ships today; DIY delays procurement by 6–12 months |

The "three months with Cursor and Claude" objection conflates prototype speed with production-grade quality. A multi-file agent avoiding regressions in a 200,000-line codebase, a tab completion model trained on millions of developer intent patterns, and enterprise compliance clearing a security review cannot be built in three months. They require scale data that takes years of production usage to accumulate.

The cost comparison is also incomplete. A five-person team spending 18 months on a credible internal alternative costs est $2–3M fully loaded, before infrastructure and opportunity cost. Cursor Business at $40/seat for a 100-person team costs $48K per year: 40–60x less over the same period, with no product roadmap distraction.

Third: data compounding. Cursor processes est 1M+ developer sessions monthly. By the time an internal build completes, Cursor's model will have trained on two more years of usage patterns no internal tool can access. Deploying Cursor now puts your team inside the flywheel; building internally puts you permanently outside it.

**Part C - Riskiest Assumptions**

First, enterprise buyers pay $40–100+/seat through formal procurement (2–5x Copilot's $19 anchor). For this to hold: a published ROI evidence library, confirmed SOC 2 Type II, and at least three referenceable Fortune 1000 deployments by 2027. Credibility: moderate. PLG traction is real; enterprise procurement conversion at scale is unvalidated.

Second, the proprietary codebase intelligence flywheel is built and defensible before model inference commoditizes to near-zero. For this to hold: Anysphere invests Series B capital in training infrastructure before Anthropic and OpenAI pricing collapse removes current differentiation. Credibility: uncertain. No public evidence of proprietary model investment or exclusive data agreements exists.

Third, Microsoft continues accepting cannibalization rather than rebuilding Copilot as AI-native for 24–36 more months. For this to hold: Microsoft's internal incentive structure delays a genuine architectural response long enough for Cursor to establish enterprise scale. Credibility: low-medium. Microsoft has executed painful strategic pivots before (Azure cannibalizing on-premises). Counter-Positioning is the most time-dependent assumption and the one most outside Cursor's control.

**Sources**

- [Hamilton Helmer's 7 Powers](https://7powers.com/) - primary moat scoring framework
- [When Code Gets Cheap, What Comes After SaaS? - Sean O'Neill](https://www.linkedin.com/pulse/when-code-gets-cheap-what-comes-after-saas-sean-o-neill-kfsve/) - Code Cost Curve, flywheel defensibility, switching cost erosion

Prior module data: Initial Framing (est $100M ARR, model dependency); Competitive Landscape (Copilot ARR, Windsurf/Continue.dev migration ease, JetBrains 30% share); Value Stack (flywheel month-18 deadline, 40–55% margin); Gap Analysis (SOC 2, HIPAA, FedRAMP gaps)
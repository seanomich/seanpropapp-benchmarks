Hamilton Helmer's 7 Powers framework identifies seven structural sources of durable competitive advantage that allow businesses to sustain above-normal returns over time (see [7 Powers](https://7powers.com/)).

**Part A - Helmer's 7 Powers Assessment**

Cursor holds genuine competitive power in two of the seven dimensions: Switching Costs and Counter-Positioning. Switching Costs are grounded in workflow embedding and codebase indexing, real today but eroding as the Code Cost Curve makes migration progressively cheaper. Counter-Positioning exists because Microsoft cannot fully replicate Cursor's context depth without disrupting the VS Code extension ecosystem that underpins its enterprise distribution advantage. No other Power reaches 3 or above: Cursor's structural defensibility is narrow and time-limited.

| Power | Score (1-5) | Trend | Assessment |
|---|---|---|---|
| Switching Costs | **3** | → | Activity Moat: Composer workflows and codebase indexing create data-rooted friction. Engineers rebuild context, retrain habits, re-integrate team workflows on any alternative. Eroding as Code Cost Curve makes AI-assisted migration faster, but durable over a 2-3 year horizon for embedded teams. |
| Counter-Positioning | **3** | ↓ | Speed Moat: Cursor iterates faster than Microsoft's integrated stack. Microsoft cannot replicate Cursor's full context depth without fragmenting the VS Code extension marketplace its enterprise distribution depends on. Window is 12-18 months before Copilot closes the product gap. |
| Network Effects | **2** | → | No structural cross-client network effect confirmed. Potential data flywheel from aggregate codebase usage exists but no published evidence of cross-client model improvement compounding with scale. No marketplace or community dynamic creates self-reinforcing growth. |
| Scale Economics | **2** | ↓ | PLG motion scales go-to-market efficiently, but model dependency on Anthropic and OpenAI means no inference cost advantage at scale. Code Cost Curve compresses the $20-40/seat floor toward sub-$5 pressure by late 2026; margin advantage is thin and narrowing. |
| Branding | **2** | → | Cursor is developer-loved, a real demand signal. Enterprise procurement requires compliance trust, not developer enthusiasm. No third-party benchmarks, no SOC 2 track record, no Accountability Moat yet. Developer brand accelerates PLG; it does not close enterprise deals above $50K. |
| Cornered Resource | **1** | → | Model-dependent on Anthropic and OpenAI, who are simultaneously primary suppliers and direct competitors. No exclusive proprietary dataset, regulatory license, or partner lock-in. Codebase training data exists but is non-exclusive. Proprietary Data Moat is aspirational, not structural. |
| Process Power | **1** | ↑ | Audit logs, data residency, and SOC 2 in-flight but unshipped. Complexity Moat and Accountability Moat are the ambition; current evidence does not support a score above 1. Trend ↑ reflects confirmed roadmap commitment only, not operational reality. |

**Part B - Replication Risks**

**DIY Risk Assessment**

| Capability | DIY Risk (Team+AI / Agents Only) | Time & Quality vs. Cursor | What They'd Miss |
|---|---|---|---|
| Multi-file codebase context | Medium / Low | 18-24 months / 36+ months | Index depth, editor-state integration, fidelity across hundreds of files |
| Autocomplete + inline editing | High / Medium | 12-18 months / 18-24 months | Latency tuning, context fidelity; approaching commodity within 18 months |
| Background Agent execution | Low / Medium | 24-36 months / 18-24 months | Reliability, audit trail, task orchestration at production scale |
| Enterprise admin + SSO | High / High | 6-12 months / 6-12 months | Nothing structural; commodity infrastructure any team can build |

**CIO Pitch: "My team could build this in 3 months with Cursor and Claude. Why should I pay an annual subscription?"**

A team with Claude can build a basic autocomplete integration in a sprint. What they cannot build in three months is the context layer. Cursor has spent three years solving codebase indexing across hundreds of files, tuning editor-state management, and building the Composer workflow that holds full project context across a multi-service codebase. The gap between line completion and genuine multi-file reasoning at scale is the product your team would be building from scratch.

Consider what that build actually contains: a model integration layer, a codebase indexer, a context management system, an editor plugin that survives VS Code update cycles, a Background Agent execution environment, and the audit infrastructure your IT and Security team requires before approving any deployment. Each is a product in its own right. Your engineers can build all of it, but those are months they are not building your product, against a competitor that has already iterated through hundreds of versions with 50,000+ engineering teams as test subjects.

The market has already run this experiment. Teams that tried to build their own alternatives lost 12-24 months and reverted. A 30-day two-team pilot costs less than one engineering hire and produces measured PR throughput data your board can verify independently. The risk of not piloting is greater than the cost of the subscription.

**Part C - Riskiest Assumptions**

**Assumption 1: Enterprise buyers accept cloud data controls without on-prem inference.**
For this to hold, IT and Security at regulated firms must judge SOC 2 Type II plus data residency sufficient, without local inference. The Discovery module established this as the primary enterprise conversion gate and left it unvalidated: fewer than 3 of 15 are confirmed hard on-prem, but the rest is hypothesis. If wrong, the $3-4B regulated TAM is structurally inaccessible and ARR growth compresses to the $1-1.5B PLG ceiling regardless of product quality.

**Assumption 2: Anthropic and OpenAI do not restrict API resale or launch competing IDEs before Cursor closes enterprise accounts.**
Claude Code is already live and targeting the same developer cohort. Anthropic is simultaneously Cursor's primary model supplier and a direct competitor. If Anthropic prices API access to compress Cursor's margin, or bundles Claude Code with enterprise Anthropic contracts, Cursor loses differentiation and margin simultaneously. This is the highest-severity structural risk in the entire analysis because it is externally controlled and Cursor has no current hedge against it.

**Assumption 3: Background Agent ships production-reliable before Anthropic or OpenAI does.**
The Value Stack module established a binary outcome: own the context layer or become a premium commodity at PLG ceiling. Background Agent is the mechanism that converts Cursor from a focused AI application into a System of Context with durable switching costs and consumption-based revenue. If Anthropic or OpenAI ship production-grade autonomous coding agents first, they capture the consumption-pricing opportunity and the highest-value DevOps cohort simultaneously. The 12-18 month deadline is not conservative; it is the outer bound.

**Credibility Assessment:** Anysphere has demonstrated genuine product velocity: $500M ARR in under three years, strong developer NPS, and a confirmed PLG motion. The product lead over Copilot is real by independent developer feedback and validated by $9B valuation. The team is credible for product execution. The enterprise transition requires simultaneously shipping compliance infrastructure, a field sales motion, third-party productivity benchmarks, and production Background Agent reliability, all within 18 months. No public evidence confirms Anysphere has enterprise go-to-market or compliance operations experience at this scale. Product credibility is high; enterprise execution credibility is an open and material question.

**Sources**

*Framework:*
- [Hamilton Helmer's 7 Powers](https://7powers.com) - primary scoring framework for all Part A analysis

*Methodology:*
- [When Code Gets Cheap, What Comes After SaaS?](https://www.linkedin.com/pulse/when-code-gets-cheap-what-comes-after-saas-sean-o-neill-kfsve/) - Code Cost Curve framing applied to Scale Economics and Switching Costs scoring; value stack compression logic
- [Build vs Buy](https://www.linkedin.com/pulse/build-vs-buy-make-beer-taste-better-sean-o-neill/) - DIY threat assessment structure used in Part B replication risk analysis

*Prior modules referenced:* Company Context, Competitive Landscape, Value Stack, Gap Analysis, Discovery and Validation Plan (all inputs cited by finding, not restated)
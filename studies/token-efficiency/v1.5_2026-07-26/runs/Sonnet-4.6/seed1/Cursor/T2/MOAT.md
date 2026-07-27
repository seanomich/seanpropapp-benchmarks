Hamilton Helmer's 7 Powers identifies the seven sources of durable competitive advantage enabling businesses to sustain above-normal returns over time ([7 Powers](https://7powers.com/)).

**Overall Defensibility**

Cursor has one Power at 3 (Counter-Positioning) and none above it, and that single Power is weakening as Copilot Workspace advances. At est $9B, the investment thesis rests entirely on building 2-3 durable Powers within 24 months - not on the current posture.

| Power | Score | Trend | Assessment |
|---|---|---|---|
| Counter-Positioning | **3** | ↓ | Microsoft faces genuine platform-neutrality tension: fully committing Copilot as VS Code's replacement risks the open-source developer trust that made GitHub dominant. Cursor's "pure AI-first, no lock-in" position exploits this. Weakening as Copilot Workspace narrows the product gap. |
| Branding | **2** | ↑ | Developer NPS and organic word-of-mouth are real top-of-funnel acquisition assets. Enterprise trust brand (VP Eng, CISO) is not yet established: no published third-party velocity benchmarks, no confirmed named enterprise reference customers publicly available. |
| Switching Costs | **2** | ↑ | Est one-day migration established in prior modules. Persistent codebase indexing could compound into data-rooted switching costs over 12-18 months of active use, but only if Cursor retains and owns the context asset rather than exporting it freely on request. |
| Network Effects | **2** | ↑ | No cross-client model improvement or marketplace dynamics today. Community and plugin ecosystem are nascent. An enterprise agent SDK would create developer ecosystem lock-in; absent today and unannounced. |
| Scale Economics | **2** | → | API costs are variable and paid to Anthropic, OpenAI, and Google: no unit cost advantage from customer growth. Engineering team scale is marginal and does not compound like logistics or proprietary data infrastructure. |
| Process Power | **1** | ↑ | Compliance stack (SOC 2 Type II, VPC deployment, audit logs) is incomplete. When built, 6-12 months of certification creates meaningful replication friction for new entrants. Tabnine owns this layer today. |
| Cornered Resource | **1** | → | No exclusive model agreements confirmed. No proprietary cross-customer training dataset. No regulatory licenses. Codebase index data belongs to customers, not Cursor. |

**PART B - Replication Risks**

| Capability | DIY Risk (Team+AI / Agents Only) | Time and Quality vs. Cursor | What They'd Miss |
|---|---|---|---|
| Tab completion | High / High | 4-8 weeks; est 70% parity | Inference routing; multi-provider cost optimization |
| Multi-file editing (Composer) | Medium / Low | 6-12 months; est 50% parity at launch | Codebase graph indexing; context management at production scale |
| Agent mode | Medium / Medium | 12-24 months; unreliable on complex production code | Orchestration reliability; real-world failure-mode handling |
| Codebase indexing | Low / Low | 18-36 months | Semantic accuracy on large codebases; iterative tuning across real workloads |
| Inference routing | Low / Very Low | 24-36 months | Multi-provider quality-cost tradeoffs optimized at customer scale |

**Skeptical CIO: "My team could build this in 3 months with Cursor and Claude."**

Your team can build a VS Code extension with Claude API integration in 3 months. That product looks like Cursor until you try to refactor something across 40 files, search semantically across a 500K-line codebase, or route inference across multiple frontier models to balance cost and quality simultaneously. Those capabilities represent 2-3 years of full-time engineering on a genuinely hard computer science problem. Your team is not buying autocomplete - they are buying a codebase context engine they cannot reasonably replicate while also shipping your core product.

The maintenance cost is the hidden argument. Your team ships v1 in 3 months, then spends the next 12 months absorbing breaking API changes from Anthropic, OpenAI, and Google model releases. Cursor's engineering team handles that once, shared across thousands of customers at a cost structure your internal build cannot match. The est $20-40/user/month line item converts one of your most expensive engineering distractions into a vendor-managed commodity.

The compliance argument closes it in any regulated or enterprise context. SOC 2 Type II and VPC deployment are 6-12 months of security engineering and certification that your CISO requires regardless of who built the tool. An internal build does not accelerate that timeline - it multiplies it, because you own the security posture rather than inheriting a vendor's. Cursor amortizes that certification work across its entire customer base; your team would bear it entirely.

**PART C - Riskiest Assumptions**

1. **Counter-positioning holds long enough to build switching costs.** Microsoft must not bundle Copilot into GitHub Enterprise at near-zero incremental cost before Cursor's compliance and context moats are established. Copilot Workspace (launched 2024) signals Microsoft is actively closing the product gap. If bundling accelerates, Cursor's primary Power collapses within 12-18 months before replacement moats are in place. Credibility: medium-low. Microsoft's incentives point directly at this risk.

2. **Compliance stack ships without sacrificing product velocity.** Anysphere must deliver SOC 2 Type II, VPC deployment, and enterprise audit logs within 6-12 months while sustaining the iteration speed that generates developer NPS. Enterprise compliance requires specialist hiring the team has not publicly committed to. Est $900M raised provides the capital; execution against competing priorities is the open risk. Credibility: medium.

3. **Gross margin holds above 60% as frontier API prices compress.** Cursor must establish enterprise pricing power before commodity alternatives narrow willingness to pay. API price compression is already occurring as Anthropic, OpenAI, and Google compete aggressively on inference pricing. Cursor has not been tested on enterprise volume discounting at scale, and its ability to raise prices to protect margin is unproven. Credibility: medium-low.

**Sources**

- [7 Powers](https://7powers.com/) - Hamilton Helmer's framework applied throughout Part A
- [When Code Gets Cheap, What Comes After SaaS?](https://www.linkedin.com/pulse/when-code-gets-cheap-what-comes-after-saas-sean-o-neill-kfsve/) - Code Cost Curve framing applied to switching cost erosion, scale economics, and DIY risk assessment
- [Build vs Buy](https://www.linkedin.com/pulse/build-vs-buy-make-beer-taste-better-sean-o-neill/) - framework applied to the CIO objection pitch and DIY capability table
- Prior module outputs (Competitive Landscape, Value Stack, Gap Analysis, JTBD) - switching cost estimates, compliance gap timelines, API cost exposure, and counter-positioning evidence
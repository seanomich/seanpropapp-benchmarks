**Value Creation Analysis**

The highest-value activity is agentic multi-file execution that compresses senior engineer time on complex refactors and feature builds (per JTBD: a 12-file refactor moving from most of a sprint to hours, hypothetical/directional, not verified customer data). Secondary value: model-neutrality as a risk-transfer good for buying offices (VP Eng/CTO, Platform/DevEx Lead), reducing vendor lock-in and renewal risk. Quantified proxy: if a fully-loaded senior engineer costs est $180-220K/yr (est $90-110/hr at 2,000 hrs), reclaiming even 3-5 hours/week per engineer implies est $14-21K/yr of value created per seat, well above current $20-40/mo per-seat list pricing. This is a capacity/output proxy, not validated willingness-to-pay; the Discovery Plan module correctly flags this as unproven with real buyers.

**Cost to Serve**

Indicative, based on public information; requires validation on re-run. Primary cost driver is third-party model API consumption (Anthropic, OpenAI, Google), which the 2025 usage-based pricing shift signals is now the dominant, revenue-sensitive cost line, not a fixed infrastructure cost. Estimated cost stack: (1) model inference/API pass-through, likely 40-60% of revenue at current blended usage given the "fast request" backlash that forced repricing; (2) compute/latency infrastructure for proprietary Tab/autocomplete models (smaller, more controllable); (3) support and enterprise onboarding, low today (self-serve-heavy) but rising as enterprise mix grows; (4) security/compliance build-out (SSO/SAML, audit logging, per Gap Analysis) is a largely fixed engineering cost, not variable cost-to-serve. Key assumption: model API costs are the single largest and most volatile line; if Cursor negotiates committed-use discounts with Anthropic/OpenAI at scale, this ratio could improve materially, an unconfirmed but plausible lever given reported ARR scale.

**Pricing Mechanic Design**

Recommend a hybrid: (a) a lower base platform seat fee covering IDE, security/admin controls, and SSO (the "trust layer," a fixed cost Cursor should recover predictably), plus (b) usage-based consumption pricing for agentic execution (tokens/compute consumed running multi-file agent tasks), with (c) enterprise-only spend caps and forecasting dashboards (per Gap Analysis MSP, already a stated build priority). This aligns revenue with actual agent usage (the value driver) rather than seat count, scales with customer success (heavier agent users pay more, consistent with value created), and is defensible against DIY because it prices the orchestration/trust layer, not the commoditizing model access itself, the one component a DIY team cannot easily replicate cheaply (SSO/audit/cost governance, rated Low DIY risk in the Moat module for a different reason: it's genuinely hard, not because Cursor owns unique IP).

**Pricing Comparison**

Cursor Pro (est $20/mo) and Business/Enterprise (est $40/mo plus usage) sit near parity with Windsurf and above GitHub Copilot's entry tier (est $10-19/mo, Microsoft-subsidized as a bundle add-on) and Amazon Q Developer's free/low-cost tier. Claude Code and Codex CLI are usage-based against their own model plans, effectively bundled/subsidized by their labs, meaning Cursor cannot win a pure price war against its own suppliers. Recommended positioning: premium-with-a-reason, priced at or slightly above Copilot/JetBrains AI, justified only if the enterprise trust/cost-forecasting layer ships (per Gap Analysis). Without that, Cursor is parity-at-best against free/bundled alternatives, a real risk the Moat Deep Dive flags (Scale Economics score of 1).

**Scenario Analysis**

Assumes blended enterprise ACV; individual/self-serve excluded from this table (captured separately in Market Sizing SOM).

| Scenario | Avg ACV (enterprise) | 10 customers | 25 customers | 50 customers |
|---|---|---|---|---|
| Conservative (price-sensitive, Copilot bundling wins) | est $60K | est $600K | est $1.5M | est $3M |
| Base case (competitive parity, some premium capture) | est $120K | est $1.2M | est $3M | est $6M |
| Optimistic (premium, trust layer differentiates) | est $250K | est $2.5M | est $6.25M | est $12.5M |

These figures reflect enterprise-segment ARR only and exclude the much larger self-serve/individual base (est 2-3M paying users per Market Sizing), which drives most near-term revenue but at far lower per-account value.

**Migration Path**

Cursor already began this transition in 2025 (seat-based to usage-based). To avoid a further revenue cliff: grandfather existing seat-only customers for a defined window (e.g., 2-3 renewal cycles), introduce usage caps as an opt-in cost-control feature before making them mandatory, and bundle the new enterprise trust/security layer as the reason to move to the new tier rather than framing it as a price increase. Communicate the change around a value milestone (SSO/audit launch) rather than a renewal deadline, reducing perceived punitive repricing, which was the source of the 2025 backlash.

**Questions to Improve This Analysis**

1. What is the actual current split between model API cost and gross revenue (i.e., true gross margin by tier)?
2. Does Cursor have committed-use or negotiated pricing with Anthropic/OpenAI/Google that materially lowers its cost-to-serve versus list API rates?
3. What percentage of current ARR is self-serve/individual versus enterprise contract, and what are actual net revenue retention rates by segment?
4. What was the magnitude and churn impact of the 2025 usage-pricing backlash, how many customers downgraded or left?
5. What price point did the largest closed enterprise deals actually clear at, and what was the security review timeline in practice (not the hypothetical 3-week figure used in Customer Quotes)?
6. What is measured usage-cost variance today (pre-caps), to validate whether the "<5% variance" scenario claim is achievable?
7. What willingness-to-pay evidence exists from actual (not hypothetical) VP Eng/CTO buyers for the model-neutrality/trust positioning versus raw agent capability?
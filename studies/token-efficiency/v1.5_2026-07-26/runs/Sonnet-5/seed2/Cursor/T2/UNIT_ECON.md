**Value Creation Analysis**

The highest-value activity differs sharply by persona, and the JTBD and Moat modules already establish that this is a governance story, not a coding-speed story. For the VP Engineering/CTO and Security/Platform Engineer personas (the largest, stickiest budget pools per the ICP), value is risk elimination and approval-cycle compression: the illustrative Raj Patel quote framed compliance approval collapsing from six months to one quarter. That is a hypothetical customer quote, not validated data, but if directionally true it unlocks contract value, not just convenience. For the Individual Software Engineer, value is cycle-time reduction on multi-file changes (illustrated, again unvalidated, as "same-day instead of hours"). These two value pools are structurally different: enterprise value is risk-adjusted deal-unlock value; individual value is productivity value that is already being commoditized by free/cheap CLI substitutes (Claude Code, Codex CLI), per the Moat Deep Dive's Power scores.

**Cost to Serve**

Indicative, based on public information; Anysphere's actual COGS were not provided and should be treated as unverified.

- Foundation model API pass-through (Anthropic/OpenAI calls for chat/agent mode) is likely the single largest variable cost and scales directly with usage-based overage revenue; this is the input most exposed to the Code Cost Curve dynamic flagged in the Value Stack module.
- Custom Tab-model training and inference infrastructure (fixed-ish cost, differentiator per Moat analysis, but not model-supplier-scale capital).
- Codebase indexing/RAG at scale for large enterprise repos (compute + storage, scales with seat count and repo size).
- Compliance certification (SOC2-equivalent audit fees, ongoing recertification, data residency infrastructure across regions) is a new, largely fixed cost the Gap Analysis flags as a 6-12 month external gate, not something engineering can compress.
- Enterprise support/onboarding (dedicated CSM, admin console, SSO integration support) scales with Enterprise-tier logo count, not usage.

**Assumption flags:** model API cost per active user is unknown and materially changes overage economics; compliance certification spend/timeline already committed by Anysphere is unknown; support cost ratio for Enterprise vs. self-serve tiers is unknown. Any of these would meaningfully move the margin picture.

**Pricing Mechanic Design**

Retain the existing per-seat base fee for the Pro/Business self-serve motion (proven, low-CAC, should not be disrupted). Layer a **governance platform fee** on Enterprise contracts, priced independent of seat count and instead scaled to audited surface area (e.g., number of repos/environments under compliance policy, or a flat platform fee tied to org size band). This aligns revenue with the value actually being sold (auditability, certification, data residency), not headcount, and is defensible against DIY: a platform team wrapping raw Anthropic/OpenAI CLI calls would need to build and recertify its own compliance layer, a cost the Gap Analysis pegs at 12-24 months of internal effort, making "buy the certified layer" cheaper than "build it" for any buyer who has priced out the alternative. Usage-based overage on premium model calls stays as-is; it already scales with value created per session.

**Pricing Comparison**

Cursor Pro ($20/user/mo) already prices roughly 2x GitHub Copilot Individual (est $10) and above JetBrains AI Assistant (est $10-20 incremental); Business ($40) prices roughly 2x Copilot Business (est $19). This is a **premium** position today, funded entirely by interactive UX quality. At Enterprise, Copilot Enterprise (est $39/user/mo) already bundles Microsoft's compliance posture; Cursor's custom Enterprise pricing cannot credibly command a premium over that list price until the certification and audit-trail gaps (Gap Analysis) are closed. Recommended stance: hold premium at Pro/Business (earned, validated PMF); price Enterprise at rough parity to Copilot Enterprise until certification ships, then re-rate to premium once governance is proven, not promised.

**Scenario Analysis**

Modeling net-new Enterprise-tier ARR only (excludes the larger existing self-serve base), using blended ACV assumptions off the ICP's $50K-$1M+ deal-size range.

| Scenario | Avg ACV (est) | 10 customers | 25 customers | 50 customers |
|---|---|---|---|---|
| Conservative | est $30K | $300K | $750K | $1.5M |
| Base case | est $75K | $750K | $1.875M | $3.75M |
| Optimistic | est $150K | $1.5M | $3.75M | $7.5M |

Optimistic assumes certification ships on schedule and Cursor earns a governance premium; Conservative assumes Copilot Enterprise price-anchors the deal and certification slips past 12 months, per the Moat Deep Dive's stated risk window.

**Migration Path**

No repricing of the existing Pro/Business seat-based base; that motion is self-funding and should not absorb transition risk. The governance platform fee launches as an **Enterprise-only add-on/upsell**, not a tier replacement, so no existing customer sees a price change. Grandfather current Business-tier customers into their existing rate; offer the governance layer as an opt-in upgrade path once SSO/audit/residency ship (Gap Analysis MSP scope), converting land-and-expand motion into the new revenue line without a cliff.

**Questions to Improve This Analysis**

1. What is actual model API cost per active user/month, and how does it vary by tier?
2. What has Anysphere already spent/committed toward SOC2-equivalent certification, and what is the real timeline?
3. What share of current ARR is Enterprise vs. self-serve Pro/Business today?
4. What is net revenue retention and churn by tier, especially Pro-to-Business conversion?
5. Do enterprise buyers have a distinct budget line for "AI governance" separate from existing AI-tooling spend, or would this cannibalize an existing line (Say/Do gap risk flagged in Discovery module)?
6. What is Copilot Enterprise's actual street price/discount behavior in competitive deals, versus list price used here?
7. Would the Agentic/Integration Developer persona pay a per-API-call premium over raw model API pricing for governed headless access, or does that persona treat governance as a cost center to avoid?

**Sources**
- [When Code Gets Cheap, What Comes After SaaS?](https://www.linkedin.com/pulse/when-code-gets-cheap-what-comes-after-saas-sean-o-neill-kfsve/) - Code Cost Curve framing applied to model API cost exposure
- Prior module context (Competitive Landscape, Value Stack, Moat Deep Dive, Gap Analysis) - basis for pricing benchmarks and cost-driver assumptions; competitor pricing figures are analyst-derived and unverified against current vendor pricing pages
**Value Creation Analysis**

Per JTBD and Customer Quotes, the highest-value activity is collapsing multi-file refactor and cross-service change work from sprint-length efforts to hours, plus cutting new-hire ramp time from est 3 weeks to under 1 week. Quantifying conservatively: an engineer earning a fully-loaded est $150-200K/year costs roughly $75-100/hour. If Cursor recovers even 3-5 hours/week of context-switching and refactor time per developer (a plausible midpoint given the quotes, though unverified at cohort scale per JTBD), that is est $12K-25K/year in recovered engineering capacity per seat, against a $20-40/month subscription cost. The value-to-price ratio is wide, which is normal for early-stage tools where willingness-to-pay hasn't yet caught up to realized value, not evidence the product is underpriced; the gap should narrow as enterprise buyers demand proof (Discovery & Validation Plan's pilot-based cycle-time measurement) rather than self-reported satisfaction.

**Cost to Serve (indicative, based on public information)**

Primary cost driver is third-party inference: Cursor routes most requests through Anthropic/OpenAI/Google APIs rather than owning the frontier model, so cost-to-serve scales directly with usage, not seats. Assumptions requiring validation on re-run: (1) blended inference cost per active developer of est $15-40/month depending on model mix and agent usage intensity (heavy agentic/multi-file sessions consume far more tokens than autocomplete-only usage); (2) Cursor's own Tab model requires ongoing training/fine-tuning infrastructure spend, a fixed cost amortized across the user base, not disclosed; (3) support and onboarding costs are low for self-serve tiers and materially higher for Enterprise (dedicated onboarding, per Future Press Release FAQ); (4) compliance infrastructure (SOC2, VPC/on-prem, per Gap Analysis) is a large one-time and ongoing cost not yet built. The critical unknown is whether Pro/Team subscription pricing currently covers heavy-usage inference cost or is subsidized by light users cross-subsidizing power users, a common SaaS-on-LLM margin risk. Confirm actual API contract terms and blended margin before treating any figure below as more than directional.

**Pricing Mechanic Design**

Recommend a hybrid: a lower base seat fee (predictable, budget-line-item friendly for Engineering Managers) plus a usage-based agent-compute component (e.g., metered "agent request" or token-based overage beyond a generous included allowance). This aligns revenue with value created (heavy agentic users generate more value and pay more, rather than a flat per-seat price for both a light autocomplete user and a heavy multi-file agent user) and gives Cursor margin protection against the same inference-cost variability that is its biggest cost risk. It is more defensible than pure seat pricing against DIY replication, since a usage component is harder for an internal team to undercut once they account for their own inference costs at scale (Moat Deep Dive Part B). Enterprise tier should layer a flat platform/governance fee (SSO, admin console, compliance) on top, since that value (Security/IT approval) is binary, not usage-scaled.

**Pricing Comparison**

| Vendor | List Price | Positioning |
|---|---|---|
| Cursor Pro/Business | est $20/$40 per seat/month | Parity to slight premium |
| GitHub Copilot Business/Enterprise | est $19/$39 per seat/month | Parity, bundled distribution advantage |
| Windsurf (Cognition) | Aggressive/promotional | Penetration, post-acquisition share rebuild |
| Claude Code / Codex CLI | Usage-metered or bundled into existing Anthropic/OpenAI plans | Penetration on incremental cost (near-zero for existing subscribers) |

Cursor is currently priced at parity with Copilot, not premium, despite the positioning module's premium ambition. This is a real gap: the "multiples of prior velocity" claim (flagged unverified in Positioning and JTBD) has to be independently benchmarked before premium pricing is defensible, otherwise Cursor is exposed on both sides, undercut on cost by first-party model-vendor tools and matched on capability-per-dollar by Copilot's bundle.

**Scenario Analysis (Year 1 ARR, Enterprise segment, est $100K-1M+ ACV band per Market Sizing)**

| Scenario | Assumed ACV | 10 customers | 25 customers | 50 customers |
|---|---|---|---|---|
| Conservative | est $80K | est $0.8M | est $2.0M | est $4.0M |
| Base case | est $150K | est $1.5M | est $3.75M | est $7.5M |
| Optimistic | est $300K | est $3.0M | est $7.5M | est $15M |

These bands assume enterprise-tier deals only; team/prosumer ARR would be additive but is priced too low per-account to materially change the enterprise investment case. Optimistic case requires the enterprise trust layer (Gap Analysis) shipping on schedule; without it, realistic conversion likely tracks Conservative-to-Base.

**Migration Path**

If moving existing per-seat Pro/Team customers toward the hybrid model, grandfather current seat pricing for 6-12 months, introduce usage metering only for new agent-heavy features (background agents, CI-triggered runs) so existing workflows see no immediate price change, and offer a transparent usage dashboard before any overage billing begins. This avoids a revenue-cliff perception while still capturing the incremental value of the heaviest agentic users going forward.

**Questions to Improve This Analysis**

1. What is Cursor's actual blended inference cost per active user, by tier and usage intensity?
2. What percentage of current ARR comes from Enterprise vs. self-serve individual/Team tiers?
3. What are current gross margins, and how much do they compress under heavy agentic (multi-file, background agent) usage specifically?
4. What is documented net revenue retention and seat expansion within existing enterprise accounts?
5. Do any non-public agreements with Anthropic/OpenAI/Google include preferential or capped API pricing?
6. What price point caused prior churn or downgrade events, and at what usage threshold?
7. What is the actual cost and timeline for SOC2/FedRAMP-equivalent certification and VPC/on-prem infrastructure build-out?

**Sources**
- [When Code Gets Cheap, What Comes After SaaS?](https://www.linkedin.com/pulse/when-code-gets-cheap-what-comes-after-saas-sean-o-neill-kfsve/) - Code Cost Curve and value-capture framing applied to the pricing mechanic and DIY-defensibility rationale.
- Prior module context (Market Sizing, Competitive Landscape, Gap Analysis, Moat Deep Dive) - basis for ACV bands, competitor pricing, and cost-driver assumptions; all figures marked "est" are indicative based on public information and require validation.
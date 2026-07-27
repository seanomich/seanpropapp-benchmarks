**Value Creation Analysis**
The activity that creates the most value for Cursor's ICP (digital-native eng orgs, 50–2,000 devs) is codebase-aware agentic editing that lifts merged-PR throughput per engineer without proportional hiring. The validated-in-direction signal from prior modules: est 20–25% throughput gain on the buyer's own repo. Quantified: a fully-loaded engineer costs est $150–250K/yr in the US; a 20% productivity lift is est $30–50K of capacity recovered per developer per year. Against a seat price of est $300–600/dev/yr, that is a 50–150x value-to-price ratio at the functional level. The second value pool, only partly captured today, is governance: letting a CISO sanction and audit every agent action, which converts ungoverned Pro-seat sprawl into a defensible enterprise line item. Value here is risk reduction (security sign-off, no lock-in to one lab), not raw productivity.

**Cost to Serve** (indicative based on public information; private-company cost structure not disclosed, flag for validation)
The dominant variable cost is frontier-model inference passed through from Anthropic/OpenAI. This is structurally different from classic SaaS: COGS scales with agentic usage, not just seats. Likely elements: (1) model inference (largest, est 40–70% of revenue for heavy agentic users on pass-through; lower where Composer-class in-house models serve the task); (2) cloud infra for codebase indexing/retrieval and storage of embeddings (rises with repo size, est moderate); (3) support and enterprise onboarding (low for self-serve Pro, materially higher for Business/Enterprise SSO and security review); (4) R&D amortization (heavy, given proprietary-model investment). Assumptions made: I assume blended gross margin sits below typical SaaS (60–75% range, not 80%+) because of inference pass-through. What would change this: the in-house inference share. If Composer-class models displace frontier calls on routine tasks, gross margin improves materially; if pass-through dominates, margin stays exposed to upstream price moves. This single variable is the largest swing in the model and requires validation.

**Pricing Mechanic Design**
A two-part tariff that decouples predictability from value capture: (1) a per-seat platform fee (Business/Enterprise) covering the IDE, codebase indexing, SSO, audit, and policy, priced as the predictable, budgetable base; plus (2) pooled usage credits at the org level for agentic/model consumption, with transparent overage. This is understandable (seat + a metered pool, like Datadog or Snowflake), predictable (org-level pooling smooths per-dev spikes), and value-aligned (heavier agent use, where more value is created, earns Cursor more without penalizing light users). Critically, attach a governance premium to the Enterprise tier (audit trails, residency, agent-API metering) so revenue rides the defensible layer, not the commoditizing inference wrapper. This is the pricing answer to the DIY/disintermediation threat: a buyer wiring lab CLIs directly gets raw generation but loses the governed substrate they are paying the platform fee for.

**Pricing Comparison**
Benchmark pricing (public): GitHub Copilot est $10–39/seat/mo (bundled into Microsoft/GitHub agreements, the "free default" anchor); Cursor Pro est $20/mo, Business est $40/seat/mo plus usage; Claude Code and Codex are usage-based on tokens with subscription tiers. Cursor should position at parity-to-premium on seat price versus Copilot, never penetration. Competing on price against a bundled incumbent is unwinnable and signals "good enough." The defensible stance: price the platform fee at modest premium to Copilot Business, justified by a measured throughput delta on the buyer's own repo, and let usage scale capture the agentic upside. Premium positioning only holds if the quarter-long side-by-side proof holds; absent it, the prosumer tier is highly price-elastic (per JTBD) and should not anchor enterprise pricing.

**Scenario Analysis** (Year 1 ARR potential per scenario; B2B account-based)

| Scenario | Avg ACV / account | 10 accts | 25 accts | 50 accts |
|---|---|---|---|---|
| Conservative (low adoption, price-sensitive, seats only) | est $40K | est $0.4M | est $1.0M | est $2.0M |
| Base (moderate, seat + usage pool) | est $120K | est $1.2M | est $3.0M | est $6.0M |
| Optimistic (strong adoption, premium + heavy agent usage) | est $300K | est $3.0M | est $7.5M | est $15.0M |

Assumptions: accounts are mid-market/enterprise eng orgs (not prosumer). ACV spread driven by seat count (50–2,000 devs) and agentic usage intensity. Conservative assumes governance/usage upsell fails and pricing compresses toward Copilot parity; Optimistic assumes the governed agent-API and usage pool both monetize. Net revenue retention, not new logos, is the dominant Year 2–3 driver and is the highest-leverage unverified input.

**Migration Path**
Cursor is already seat-plus-usage, not pure seat, so the transition is an evolution, not a cliff. Move existing Business customers to the two-part tariff by (1) grandfathering current seat pricing and introducing the usage pool as additive credits, not a repricing; (2) bundling a generous initial credit allotment so no account sees a bill increase at switchover (avoids the revenue cliff and the churn trigger); (3) introducing the governance/agent-API premium as a new Enterprise tier rather than re-tiering existing seats, so expansion is opt-in and ARR-accretive. Communicate via usage dashboards first (show value before charging), then convert at renewal. The risk is reverse: under-pricing the usage pool and leaving agentic value uncaptured. Model both cannibalization (heavy users currently flat-rate) and expansion before setting credit thresholds.

**Questions to Improve This Analysis**
1. What share of inference now runs on proprietary Composer-class models versus pass-through to Anthropic/OpenAI, and what is the resulting blended gross margin?
2. What is the verified enterprise vs prosumer revenue split, and net revenue retention by segment?
3. What is realized blended ARPU per developer today, and how elastic is it as usage pass-through rises?
4. What is fully-loaded cost-to-serve per active agentic seat at peak usage (the pricing floor)?
5. In side-by-side enterprise trials, does the est 20–25% throughput lift hold on large monorepos, behaviorally measured?
6. What is enterprise willingness-to-pay for governance/audit specifically, separable from the IDE seat?
7. What is CAC and payback for the enterprise motion (versus near-zero bottoms-up CAC), as deals shift to procurement-led sales?

Sources:
- [GitHub Copilot pricing](https://github.com/features/copilot) - incumbent seat benchmarks (marketing-sourced)
- [Cursor pricing](https://www.cursor.com/pricing) - seat and usage structure (marketing-sourced, treat as estimate)
- [Anthropic Claude Code](https://www.anthropic.com/claude-code) - usage-based pricing comparator
- When Code Gets Cheap, What Comes After SaaS? (S. O'Neill): https://www.linkedin.com/pulse/when-code-gets-cheap-what-comes-after-saas-sean-o-neill-kfsve/ - pricing the defensible layer above commoditizing inference
- Prior modules (Competitive Landscape, Value Stack, Market Sizing, Moat Deep Dive) - pricing benchmarks, margin exposure, throughput value, NRR as the key unknown
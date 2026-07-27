**Value Creation Analysis**

The primary value unit is developer time recovered. Prior module analysis (40% PR uplift, 6-to-2-week onboarding compression, 30% fewer review rounds) implies a 50-developer team at est $150K fully loaded cost generates est $7.5M annual payroll. A 20-25% velocity lift recovers est $1.5-1.9M in annual output. At $40/user/mo, 50 seats cost $24K/yr: a 60-80x gross ROI. This anchor is credible to VP Engineering but will not survive CFO procurement review without independently verifiable sprint-level metrics (see JTBD module). The recoverable value is team-level, not individual: this has direct implications for pricing mechanic design.

**Cost to Serve** (indicative, public information - validate before enterprise pricing decisions)

- API costs (Anthropic/OpenAI): est 40-60% of revenue. The largest single COGS driver, undisclosed publicly, and subject to supplier pricing change with no contractual floor confirmed
- Infrastructure (context indexing, codebase sync, VS Code fork): est 5-10% of revenue
- Support and CS: near-zero in PLG today; est 10-15% at enterprise scale with dedicated CS headcount
- Compliance tooling (SSO, audit logging, SOC 2 infrastructure once built): est 2-5%
- Implied gross margin: est 30-50%. This is structurally below the 70%+ SaaS benchmark and cannot fund the intelligence layer build without continuous dilutive capital raises. Assumption: API pricing held flat. Any Anthropic/OpenAI price increase compresses margins linearly and simultaneously erodes product differentiation if Cursor is forced to route to cheaper, lower-quality models.

**Pricing Mechanic Design**

Current seat-only pricing ($20-$40/mo) captures individual presence, not team-level value. Recommended: hybrid seat plus usage tier.

- Base seat: $50-60/user/mo (access, context indexing, codebase sync) - predictable for budgeting
- Usage overage: per-1,000 AI tokens or per agent task above a monthly threshold - aligns Cursor revenue with actual AI consumption
- Team intelligence add-on: $20-30/team/mo flat fee for org-level context persistence, PR analytics, and cross-team learning - the defensible premium layer

This structure is predictable (buyers can budget the base), scales with customer success (heavy users pay proportionally more), and is defensible (the intelligence add-on is not replicable by Copilot at $0 marginal cost today).

**Pricing Comparison**

| Vendor | Price | Model | Position |
|---|---|---|---|
| GitHub Copilot | $10-39/user/mo | Seat | Penetration (bundled default) |
| Windsurf/OpenAI | est $15/user/mo | Seat | Penetration (post-acquisition) |
| Amazon Q | $19/user/mo | Seat | Penetration (AWS bundled) |
| Tabnine | $12-39/user/mo | Seat | Parity (compliance premium) |
| Cursor (current) | $20-40/user/mo | Seat | Parity |
| Cursor (target) | $60-100/user/mo + usage | Hybrid | Premium |

Cursor's current pricing is parity against Copilot on a per-seat basis. The target state is a 2-2.5x step-up requiring measurable ROI evidence and compliance stack to justify. Without sprint-level metrics, enterprise buyers default to Copilot at $39/user bundled into GitHub Enterprise at near-zero switching cost.

**Scenario Analysis**

| Scenario | ARPU | Customers | Avg Seats | Year 1 ARR |
|---|---|---|---|---|
| Conservative | $40/user/mo | 10 | 50 | est $240K |
| Base | $60/user/mo | 25 | 100 | est $1.8M |
| Optimistic | $80/user/mo | 50 | 200 | est $9.6M |

These scenarios model net-new enterprise logo acquisition on the target hybrid pricing mechanic only. Cursor's PLG base (est $100M ARR) is not reflected here. The optimistic case (50 logos, 200 seats, $80/seat) generates est $9.6M incremental enterprise ARR in Year 1 - meaningful but not transformative unless the enterprise motion compounds rapidly into Year 2 and 3.

**Migration Path**

1. Grandfather all existing Business tier accounts ($40/seat) for 12 months; introduce usage overages at month 7 with a 60-day notice period.
2. Net-new enterprise logos (50+ seats) priced at $60-80/seat plus usage from day one; no legacy pricing available above that threshold.
3. Team intelligence add-on offered free for 90 days at renewal to drive adoption before billing begins.
4. At month 12, migrate grandfathered accounts with 60-day notice; offer annual pre-pay at $50/seat (blended step-up) to reduce churn friction and improve revenue predictability.

This sequences the revenue step-up over 12 months, avoiding a cliff while extracting premium from net-new enterprise accounts immediately.

**Questions to Improve This Analysis**

1. What is Cursor's current gross margin, and what percentage of COGS is Anthropic/OpenAI API cost? This single figure sets every pricing floor and scenario estimate in this module.
2. At what per-user token consumption level do heavy users go margin-negative under current pricing? This defines overage tier thresholds.
3. What do converted Business tier accounts show at renewal: seat expansion rates and churn rates? Revealed behavior is more reliable than stated willingness-to-pay.
4. Has any customer paid above $40/user/mo via a custom enterprise contract? If yes, what justified the premium in their framing?
5. What is average AI interactions per developer per day, segmented by seniority and team size? This calibrates usage-based overage design.
6. At what seat count do enterprise accounts trigger formal procurement and security review? This defines the self-serve ceiling and enterprise floor for pricing tier design.
7. What does Anthropic's commercial roadmap suggest about API pricing over the next 24 months? Any pricing signal from the primary supplier is the single most important cost-side input for this module.

**Sources**

- [Hidden Revenue Leaks - Sean O'Neill](https://www.linkedin.com/pulse/hidden-revenue-leaks-test-your-assumptions-sean-o-neill/) - assumption testing applied to pricing floor and margin estimates
- [When Code Gets Cheap, What Comes After SaaS? - Sean O'Neill](https://www.linkedin.com/pulse/when-code-gets-cheap-what-comes-after-saas-sean-o-neill-kfsve/) - value stack and COGS structure for API-dependent SaaS
- [Cursor pricing page](https://cursor.com/pricing) - current tier structure and public pricing
- [GitHub Copilot pricing](https://github.com/features/copilot) - competitive benchmark
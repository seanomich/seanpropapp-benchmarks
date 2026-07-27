**Value Creation Analysis**

Prior modules established a 30-45% time-to-ship reduction (Marcus Chen: 38% across 80 engineers). At a US loaded engineering cost of est $150K/year, a 40-engineer team capturing 35% productivity gain generates est $2.1M in recovered engineering capacity annually. Cursor Business at $40/user/month costs that team est $19,200/year: a value-to-price ratio of est 110:1. This is classic under-priced infrastructure - the business captures less than 1% of documented value. Pricing headroom is substantial, but only unlocked when Cursor produces third-party validated benchmarks. Without that evidence, the ratio is a hypothesis, not a sales close.

**Cost to Serve**

*Indicative based on public information; Cursor's actual cost structure is undisclosed.*

- Inference (OpenAI/Anthropic/Google): est $6-15/user/month at current usage intensity; the dominant and most variable cost line. Background Agents will increase this materially per session when shipped.
- Cloud infrastructure (beyond inference): est $1-3/user/month
- Support and customer success: est $1-3/user/month; higher at enterprise tier
- Enterprise onboarding: est $5-15K per account (one-time)

Implied gross margin: est 40-60% at Pro tier, 55-70% at Business tier, 75-85% at Enterprise tier. The greater than 70% gross margin required for a PE infrastructure multiple is achievable only at Enterprise ARPU. This is not a footnote - it is the central investment thesis dependency.

**Pricing Mechanic Design**

The current seat model under-captures value and compresses margins at lower tiers.

- Pro ($20/user/month): retain as PLG entry and net promoter engine; not the margin engine
- Business ($50-60/user/month, 10-seat minimum): increase from $40; defensible given Copilot Business at $19 is functionally inferior on multi-file tasks; minimum seat threshold filters individual expensers
- Enterprise (negotiated, floor est $80-120/user/month): outcome-indexed annual contract; productivity baseline audit in week 1; volume tiers at 100/500/1,000 seats; includes SOC 2 SLA, VPC deployment, dedicated CSM
- Usage overage: per-session metering for Background Agents once shipped; prevents margin blowout as agentic workloads scale

**Pricing Comparison**

| Tier | Cursor | GitHub Copilot | Windsurf | Amazon Q |
|---|---|---|---|---|
| Individual | $20/mo | $10/mo | $15/mo | Free/$19 |
| Team/Business | $40/mo (proposed $50-60) | $19/mo | Not confirmed | $19/mo |
| Enterprise | Negotiated | $39/mo | Not confirmed | Negotiated |

Cursor positions as premium at Business and Enterprise tiers. The premium is defensible today on Composer multi-file capability. It becomes indefensible if Microsoft ships credible multi-file Copilot within 12-18 months, as established in the Moat Deep Dive. Pricing strategy must front-run that risk by locking enterprise contracts before the parity window closes.

**Scenario Analysis**

Modeled on enterprise accounts (est ACV $120K-$350K). Year 1 ARR by customer count.

| Scenario | ACV Basis | 10 Customers | 25 Customers | 50 Customers |
|---|---|---|---|---|
| Conservative (price-sensitive, compliance delays) | $120K | $1.2M | $3.0M | $6.0M |
| Base Case (SOC 2 shipped, 500-seat deals) | $200K | $2.0M | $5.0M | $10.0M |
| Optimistic (Background Agents live, 1,000+ seat deals) | $350K | $3.5M | $8.8M | $17.5M |

Year 1 enterprise ARR is modest against a $200M+ total base. The enterprise motion compounds in years 2-3 as cohorts expand. NRR above 120% (standard for well-run enterprise SaaS) is the variable that justifies the GTM investment and the $9.25B valuation multiple.

**Migration Path**

Cursor's existing customer base is predominantly individual and team-tier on seat-based contracts. Migration risks a revenue cliff only if Business-tier pricing increases without corresponding value additions.

- Grandfather current Business customers at $40 for 12 months; notify of revised pricing at contract renewal
- Introduce Enterprise as a new SKU, not a price increase on existing accounts
- Use enterprise pilots (one team, 60-day trial, productivity audit) as the conversion mechanism rather than a pricing negotiation
- Tie Business-to-Enterprise upsell to SOC 2 certification and VPC deployment milestones; do not sell Enterprise SLA before those capabilities ship

**Questions to Improve This Analysis**

1. What is actual inference cost per user per month at Business tier today, and how does it change during a three-hour Composer session on a 500K-line codebase?
2. What is current Business-tier gross margin after all infrastructure, support, and model costs?
3. What is the observed conversion rate from individual Pro to team Business contracts, and what is the median team size at conversion?
4. At what ACV do enterprise prospects require dedicated CSM and SE support, and what is the fully-loaded annual cost of that coverage per account?
5. Have any enterprise pilots produced third-party-validated productivity benchmarks (transaction data, not developer surveys), and what payback period do they imply at current pricing?
6. What is the average contract length and auto-renewal rate at Business tier, and what is churn by cohort vintage?
7. What are Anthropic's and OpenAI's inference pricing commitments at Cursor's usage tier, and do those commitments survive a change-of-control at either provider?

**Sources**

- [Sean O'Neill - When Code Gets Cheap](https://www.linkedin.com/pulse/when-code-gets-cheap-what-comes-after-saas-sean-o-neill-kfsve/) - Value stack and margin compression framing applied to under-priced infrastructure analysis
- [Sean O'Neill - Hidden Revenue Leaks](https://www.linkedin.com/pulse/hidden-revenue-leaks-test-your-assumptions-sean-o-neill/) - Assumption testing framework applied to value-to-price ratio and migration path
- [Cursor Pricing Page](https://cursor.com/pricing) - Current tier structure and published pricing
- [GitHub Copilot Pricing](https://github.com/features/copilot) - Competitive benchmark pricing
- Prior modules (ICP, JTBD, Competitive Landscape, Gap Analysis, Value Stack, Moat Deep Dive) - Evidence basis for value creation figures, cost assumptions, and scenario inputs
**Value Creation Analysis**

Primary value: reduced code review cycles and iteration time. Customer quote: "Cursor cut our review cycle from two days to four hours. We ship 20% faster." For a 50-engineer team, this reclaims est 2-3 developer-hours per week per person, translating to est $150K-$250K annual labor value at fully-loaded cost. Secondary value: model cost arbitrage and vendor independence. Enterprise interviews (prior module) estimate 25-30% savings through multi-model switching (est $10K-$30K annually per team). Combined: est $180K-$330K annual value per 50-engineer organization, justifying willingness-to-pay floor of $12K-$24K annually.

**Cost to Serve** (Indicative; requires validation)

Model API costs: est 35-45% of revenue, assuming Cursor routes requests through Claude and GPT-4 at standard API rates. Support and onboarding: 10-15% (email for Pro; dedicated account management for enterprise). Payment and operations: 2-3%. Enterprise compliance burden: currently underestimated. SOC 2 Type II maintenance, audit support, DPA administration represent est $100K-$200K Year 1 operational cost, not reflected in current pricing. True cost-to-serve for enterprise: est 50-60% of revenue vs. 45-55% for SMB. Flag: pricing model must account for compliance-service complexity, or enterprise margin expectations are unmet.

**Pricing Mechanic Design**

Current $20/mo Pro and $600/mo Team are underpriced relative to value created ($180K-$330K annually). Proposed hybrid model:

**Individual Pro:** $20/mo (unchanged; volume, minimal support). **Team Tier:** $60-80 per developer per month (5-dev minimum $300-400/mo, scales transparently with team size). Rationale: aligns revenue with developer value and consumption; avoids seat-count ambiguity. **Enterprise:** Custom anchored to developer headcount + consumption + compliance services, est $50K-$150K annually for 100-engineer orgs. Includes SOC 2, DPA, audit trails, dedicated support.

Defensibility against DIY: 50-engineer team at Team tier ($1,500-$2,000/mo, or $18K-$24K annually) avoids $300K-$500K DIY build + $80K-$120K annual maintenance. SaaS payback: 2-3 years operational cost. DIY remains viable only for 500+ engineer organizations with internal infrastructure teams.

Defensibility against Copilot: Cursor proposed at $60-80/dev (est $720-960/mo for 12-person team) undercuts Copilot Team at $1,200/mo by 20-35% with superior context and multi-model flexibility. Competitive positioning: parity pricing, premium features. Copilot retains enterprise compliance and Microsoft ecosystem lock-in; Cursor retains developer preference and optionality. Both advantages are narrow and eroding.

**Pricing Comparison**

| Product | Individual | Team (12-person) | Enterprise |
|---|---|---|---|
| **GitHub Copilot** | $20/mo | $1,200/mo | Custom $50K-$150K+ |
| **JetBrains AI** | $50/yr bundled | $50/yr bundled | Custom |
| **Claude for VS Code** | Usage-based | $200-800/mo at scale | Custom API |
| **Cursor (Proposed)** | $20/mo | $720-960/mo | $50K-$150K |

**Scenario Analysis (Year 1 ARR)**

Assumptions: mix of 10/25/50 paying customer accounts (freemium conversion 8-12%, avg team size 8-12 developers). Enterprise deals remain pilot-stage (long sales cycles).

**Conservative:** 10 team accounts, 8 developers avg at $60/dev/mo. Team ARR: (10 × 8 × $60 × 12) = $57.6K. Plus 50 Pro individuals at $20/mo: $12K. **Total: est $70K ARR.** Assumes Copilot retains dominance; Cursor remains niche.

**Base Case:** 25 team accounts, 12 developers avg at $70/dev/mo. Team ARR: (25 × 12 × $70 × 12) = $252K. Plus 200 Pro: $48K. Plus 1 enterprise pilot at $75K: $75K. **Total: est $375K ARR.** Market validation from 2-3 reference customers drives mid-market adoption.

**Optimistic:** 50 team accounts, 15 developers avg at $75/dev/mo. Team ARR: (50 × 15 × $75 × 12) = $675K. Plus 500 Pro: $120K. Plus 2 enterprise at $100K each: $200K. **Total: est $1M ARR.** Assumes Fortune 500 pilots, enterprise compliance maturity, developer momentum.

**Migration Path**

Current est 20-30 Team accounts at $600/mo ($144K-$216K annual revenue at risk). Grandfathered pricing for 12 months; new Team accounts migrate to $60-80/dev. Expected churn: 10-20% of legacy (migration to Copilot). Offset: 3-5x revenue from new customers. Net Year 1 impact: +$150K-$250K after churn, assuming 40 new Team accounts.

**7 Critical Questions**

1. **What is actual CAC by segment** (Pro organic, Team sales-assisted, Enterprise GTM)? Does freemium-to-paid remain sub-$100 or has it risen?

2. **Monthly churn by cohort:** If churn exceeds 5%, LTV/CAC drops below 3x and unit economics break. Current data?

3. **Enterprise price elasticity:** Do prospects actually pay 20-30% premium for optionality vs. Copilot, or is stated preference unvalidated? (Proposal assumes $50K-$150K ACV.)

4. **Model API cost sensitivity:** If Anthropic/OpenAI raise pricing 30-50%, what margin impact? Assumption: stable pricing. Validation needed.

5. **Team tier adoption elasticity:** Will $720-960/mo price point (vs. current $600/mo) increase resistance? What volume tradeoff is acceptable?

6. **Enterprise compliance ROI:** Does SOC 2 + DPA investment ($100K-$200K Year 1) actually shorten sales cycles 20-25% (12-16 weeks vs. 20+), justifying operational spend?

7. **DIY capture by large tech:** Of est $1B-$2B at-risk TAM (500+ engineer orgs), what percentage build internal IDEs vs. subscribe? If 30%+, TAM shrinks 25-50%.

Sources

- Cursor public pricing (cursor.sh)
- GitHub Copilot pricing and documentation (github.com/features/copilot)
- JetBrains AI pricing (jetbrains.com)
- Anthropic Claude API documentation (anthropic.com)
- Prior modules: Customer Quotes, Competitive Landscape, Jobs To Be Done, Future Press Release, Value Stack, Moat Deep Dive
- When Code Gets Cheap, What Comes After SaaS: https://www.linkedin.com/pulse/when-code-gets-cheap-what-comes-after-saas-sean-o-neill-kfsve/
- Build vs Buy: https://www.linkedin.com/pulse/build-vs-buy-make-beer-taste-better-sean-o-neill/
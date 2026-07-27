**Value Creation Analysis**

The highest-value activity Cursor delivers is PR cycle time compression at the team layer, not individual keystrokes. For a 100-engineer team at $150K fully-loaded cost ($15M/yr total engineering spend), one-third of time on automatable tasks equals $5M addressable. A 20-40% improvement generates est $1M-$2M/yr in recovered capacity against est $40K-$100K/yr in Cursor enterprise spend; implied ROI is 10-20x. For agentic pipeline builders (Raj Pillai persona: 400 automated jobs/day), value shifts from individual productivity to infrastructure throughput, and seat pricing materially underprices that use case.

**Cost to Serve** (indicative based on public information)

Three primary cost drivers, none publicly disclosed by Cursor:
- Inference pass-through: est 15-25% of revenue. Every Tab completion, Composer session, and agentic run consumes Anthropic/OpenAI tokens. Assumption: Cursor holds volume discounts reducing per-token cost 20-30% below published rates; unconfirmed.
- Infrastructure (codebase indexing, hosting): est 5-10% of revenue; scales with seat count, not linearly with usage.
- Support and CS: est 5-8% of revenue. PLG motion keeps this low; enterprise CSM adds est $80K-$120K per named account annually.

Implied gross margin: est 57-75%. If Anthropic raises API prices 30%, margin compresses est 5-8 points immediately. That sensitivity is the primary financial risk in this model.

**Pricing Mechanic Design**

Seat-only pricing underprices heavy agentic use and fails to capture infrastructure-scale value. Recommended structure: seat floor plus consumption overlay.
- Pro: $15/mo per seat (from current $20) with included monthly token budget covering typical interactive use
- Business: $35/mo per seat with higher included budget plus team context features
- Enterprise: $45-$55/mo per seat plus consumption billing above threshold at est $0.05-$0.10 per 1K tokens
- Agentic API tier (new): consumption-only at est $0.08-$0.15 per 1K tokens with enterprise SLA; captures Raj Pillai personas currently routing spend to raw Anthropic APIs

Revenue rises with usage depth, not headcount. Included seat budget covers 95% of typical interactive use. DIY defense: custom build at est $750K startup cost vs. est $5K-$15K/yr Cursor API access (per Moat digest).

**Pricing Comparison**

| Competitor | Individual | Enterprise | Model |
|---|---|---|---|
| Cursor (current) | $20/mo | Custom | Seat-based |
| GitHub Copilot | Free / $10-$19/mo | $39/seat | Seat-based |
| Windsurf | Free / $15/mo | TBD | Seat-based |
| Claude Code | Incl. $100/mo Max | TBD | Consumption |
| Amazon Q | Free / $19/mo | Custom | Seat + usage |

Cursor's current $20/mo Pro carries a slight premium over Copilot and Windsurf with limited market differentiation at that tier. The hybrid model positions Cursor at a premium enterprise price point (justified by context depth and agentic capability) while lowering the Pro seat floor to compete against free-tier entrants. Amazon Q's consumption model provides public evidence that enterprise buyers accept usage-based pricing for agentic workloads.

**Scenario Analysis** (enterprise direct-sales motion, Year 1, indicative)

| Scenario | New Enterprise Accounts | Avg Seats | Blended ACV | Year 1 ARR |
|---|---|---|---|---|
| Conservative | 10 | 150 | $32K | est $320K |
| Base | 25 | 200 | $54K | est $1.35M |
| Optimistic | 50 | 300 | $90K | est $4.5M |

Conservative assumes no consumption uplift, seat pricing only, price-sensitive buyers. Base assumes 20% consumption uplift above seat floor. Optimistic assumes 40% consumption uplift at $50/seat enterprise pricing. These model incremental enterprise ARR from a direct-sales motion layered onto the existing $200M+ PLG base, not total company ARR. Total ARR trajectory requires cohort retention data not available publicly.

**Migration Path**

Three phases, prioritizing revenue continuity:

Phase 1 (months 1-6): honor all existing annual contracts at current pricing. Introduce hybrid pricing for new enterprise accounts only.

Phase 2 (months 6-12): at renewal, offer two paths: seat-only with a 5-10% annual price increase, or hybrid seat plus consumption at a lower seat floor with included usage credits. Heavy users self-select to hybrid based on actual workload.

Phase 3 (months 12-18): deprecate seat-only for new accounts above 50 seats. PLG and Pro monthly users retain current structure; introduce optional consumption credits for users approaching monthly limits.

Risk: forcing Pro monthly migration risks churn to Copilot free tier. Sequence consumption migration enterprise-first only.

**Questions to Improve This Analysis**

1. What is Cursor's gross margin by tier (Pro, Business, Enterprise)? Inference pass-through (est 15-25%) is the single highest-impact unknown in the model; this answer changes every pricing floor calculation.
2. What is average token volume consumed per seat per month by tier? This determines the included consumption threshold and the overlay price floor required to preserve margin.
3. What are the specific terms of Cursor's inference contracts with Anthropic and OpenAI, including volume discounts, minimum commits, and renegotiation windows?
4. What is NRR for enterprise cohorts of 50-plus seats at 6 and 12 months? The $9B valuation requires NRR above 120%; this number is load-bearing for the exit story.
5. What percentage of Pro users currently hit monthly usage limits? This proxies latent consumption pricing demand within the installed base before any product change.
6. What token volume and cost-per-job does a Raj Pillai-style 400 PR-analysis jobs/day workload represent at current Anthropic/OpenAI API rates? This anchors the agentic API tier price floor.
7. What is the average CAC for enterprise accounts closed via PLG champion conversion versus outbound sales? This determines whether a direct enterprise sales motion is accretive at current ACV levels or requires higher deal sizes to pencil.

**Sources**

*Competitive pricing*
- [GitHub Copilot pricing](https://github.com/features/copilot) - individual and enterprise tier pricing used in comparison table
- [Windsurf pricing](https://windsurf.com/pricing) - free and Pro tier pricing
- [Amazon Q Developer pricing](https://aws.amazon.com/q/developer/pricing/) - individual and Pro tier; consumption model evidence

*Frameworks and methodology*
- [When Code Gets Cheap, What Comes After SaaS? (Sean O'Neill)](https://www.linkedin.com/pulse/when-code-gets-cheap-what-comes-after-saas-sean-o-neill-kfsve/) - Code Cost Curve framing applied to pricing mechanic design; value concentration in workflow layer informs consumption tier rationale
- [Hidden Revenue Leaks (Sean O'Neill)](https://www.linkedin.com/pulse/hidden-revenue-leaks-test-your-assumptions-sean-o-neill/) - assumption-testing structure applied to Questions section

*Prior module context*
- Moat Deep Dive digest: DIY build cost est ($750K startup; $1.5M-$2M/yr maintenance) used in pricing mechanic defense rationale
- Competitive Landscape digest: competitor pricing and threat ratings used directly in Pricing Comparison section
**NIHITO - Nothing Important Happens In The Office.** These hypotheses MUST be validated with real prospects and clients, not by internal consensus. The world is full of failed companies with well-built products that the universe did not want. The press release we just wrote is a hypothesis document, not a strategy document. Every claim in it must be tested with real people who would actually pay for this.

**Executive Summary**

We are validating three interlocking hypotheses: that enterprise buyers want to consolidate product analytics and progressive delivery onto one vendor; that VP Product and VP Engineering can be co-sold as a unified buying unit; and that the unified flag-to-adoption data model is technically deliverable at scale within 12 months of close. Together, these hypotheses underpin the platform multiple exit thesis - any single failure collapses the deal rationale from platform story to bundled point-solution. The two-track approach sequences Early Adopter validation (weeks 1–4) against Pendo accounts already paying for LaunchDarkly under a separate contract, where friction is lowest and signal is fastest, before Core TAM validation (weeks 3–8) tests whether the platform story holds for net new enterprise logos.

**Track Definitions**

Core TAM: VP Product and VP Engineering buyers at mid-market to enterprise B2B SaaS companies (200–5,000 employees), representing the platform multiple exit thesis.

Early Adopter: Existing Pendo enterprise accounts already paying for LaunchDarkly separately (est 500–1,000 accounts), with the lowest switching cost and fastest validation signal on cross-sell willingness.

| Assumption to Test | Risk if Wrong | Validation Approach | Success Criteria and Timeline |
|---|---|---|---|
| Enterprise buyers prefer consolidating product analytics and progressive delivery onto one vendor over maintaining best-of-breed point solutions. **[Desirability]** Track: Both | Platform thesis collapses. The acquisition exits at a point-solution multiple (6–8x ARR) rather than a platform multiple (10–14x ARR). Deal rationale requires full reframing. | 15–20 discovery calls: 8 existing Pendo+LaunchDarkly dual-contract accounts, 7 prospective ICP accounts. Ask about consolidation intent, not product features. Separately interview IT procurement leads on vendor rationalization priorities. | 60%+ express active consolidation intent or prior consolidation behavior. Weeks 1–4. |
| VP Product and VP Engineering will co-champion a single platform purchase rather than running separate vendor evaluations. **[Desirability + Feasibility]** Track: Core TAM | Sales motion fails. Two-buyer coordination breaks deals or extends sales cycles past 12 months, undermining Year 2 ARR targets and increasing CAC materially. | Interview 10 existing dual-contract accounts to map the actual purchase path: joint evaluation or organic expansion? Interview enterprise AEs who have attempted dual-persona deals. | Evidence of 3+ joint evaluations or executive sponsors actively bridging VP Product and VP Engineering. Weeks 2–5. |
| Post-release reconciliation friction is painful enough that buyers pay a premium over a two-vendor API integration. **[Desirability + Viability]** Track: Early Adopter | Positioning deflates to cost savings, not outcome improvement. Price premium cannot be defended and deal economics require revision. Stat of "3 days to 3 hours" is unverified. | 45-minute structured interviews with 10 PMs and 10 VP Products at Pendo accounts also using LaunchDarkly. Show a unified dashboard prototype only after interviewees describe their current workflow unprompted. | 70%+ describe manual reconciliation as a significant blocker before seeing any prototype. Weeks 1–3. |
| Enterprise identity systems across Pendo and LaunchDarkly can be joined reliably at scale with acceptable data accuracy. **[Feasibility]** Track: Core TAM | Unified dashboard produces inaccurate or incomplete data. Enterprise customers churn on the core platform promise. This single technical failure invalidates the entire product story post-close. | Technical discovery: 5–8 engineering architecture interviews at dual-contract enterprise accounts. Map identity models in use (email vs. UUID vs. device ID). Engage LaunchDarkly engineering team for SDK-level identity audit pre-close. | Fewer than 15% of target accounts use identity models requiring custom professional services to resolve. Weeks 2–6. |
| Statsig does not reach 500+ enterprise accounts before Pendo ships a functional unified data model (est 12–18 months post-close). **[Viability]** Track: Both | Competitive window closes. Statsig establishes native integration as the category standard. The platform exit multiple becomes materially harder to defend with Pendo positioned as a catch-up story. | Win/loss analysis: 10 interviews with accounts that chose Statsig in the last 12 months. Map decision criteria and Statsig's key messages. Monitor Statsig enterprise sales hiring velocity via job postings as a leading indicator. | Statsig wins fewer than 30% of competitive evaluations on integrated platform narrative alone. Weeks 1–4. |

**Interview Script: Assumption #1 (Most Devastating if Wrong)**

Persona: VP Product or VP Engineering at a current Pendo enterprise account also paying for LaunchDarkly under a separate contract.

1. Walk me through your current release process, from the decision to flag a feature through to declaring it a success. What tools touch that workflow at each step?
2. How do you combine flag data and adoption data in a post-release retrospective? Who owns that reconciliation, and how long does it take?
3. Have you ever seriously evaluated consolidating your analytics and progressive delivery tools onto a single vendor? What stopped you or slowed you down?
4. If one vendor could replace both LaunchDarkly and Pendo, what would it have to do better than your current two-product setup to earn the switch?
5. How do VP Product and VP Engineering at your company make a shared tooling purchase? Have you co-evaluated a platform together before?
6. What would keep you with two separate best-of-breed tools even if a credible integrated alternative existed at a similar combined cost?
7. What is the one thing a combined platform must get right in the first six months for you to recommend renewal?

**Sources**

- [IDEO Desirability/Feasibility/Viability](https://designthinking.ideo.com) - framework applied to assumption risk classification throughout the table
- [Jobs To Be Done - HBR](https://hbr.org/2016/09/know-your-customers-jobs-to-be-done) - discovery interview structure and question sequencing informed by JTBD methodology
- [Hidden Revenue Leaks: Test Your Assumptions](https://www.linkedin.com/pulse/hidden-revenue-leaks-test-your-assumptions-sean-o-neill/) - assumption validation discipline and sequencing logic applied throughout
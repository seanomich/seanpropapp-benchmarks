**NIHITO - Nothing Important Happens In The Office.** These hypotheses must be validated with real prospects and clients, not by internal consensus. The world is full of failed companies with well-built products that the universe did not want. The press release we just wrote is a hypothesis document, not a strategy document. Every claim in it must be tested with real people who would actually pay for this.

**Validation Plan: Executive Summary**

This plan stress-tests the five assumptions most likely to kill the Pendo-LaunchDarkly investment thesis before capital is committed at scale. The central risk is not product feasibility: it is whether buyers will pay a platform premium for a closed-loop they can approximate today via APIs. Two tracks run in parallel. The Early Adopter track (weeks 1-4, mid-market CPTO-led accounts, 50-500 employees) generates fast signal on willingness-to-pay and champion dynamics. The Core TAM track (weeks 3-8, enterprise accounts with separate VP Product and VP Engineering budget holders) tests whether the dual-buyer motion is commercially viable at the scale required to justify the acquisition price.

**Track Definitions**

**Early Adopter track:** Mid-market SaaS (50-500 employees), active AI product roadmap, CPTO or unified engineering-product leader, currently using Pendo and LaunchDarkly separately or approximating with DIY integrations. Weeks 1-4.

**Core TAM track:** Enterprise SaaS (200-5,000 employees), separate VP Product and VP Engineering budget holders, est $60K+ ACV deal capacity. Weeks 3-8.

**Top 5 Assumptions to Validate**

| Assumption to Test | Risk if Wrong | Validation Approach | Success Criteria + Timeline |
|---|---|---|---|
| Buyers will pay a premium above two standalone licenses for integrated cohort management. **[Desirability + Viability]** Both tracks. | Acquisition thesis collapses to vendor consolidation; est $350M ARR target unreachable; exit multiples compress to point-solution range. | 20 interviews: 10 current Pendo customers, 10 current LaunchDarkly customers, no overlap. Use pricing anchoring: show current combined spend, probe willingness-to-pay for native integration. Prioritize behavioral evidence over stated intent. | At least 12 of 20 confirm 15%+ premium tolerance and can name a budget line to fund it. Week 4. |
| Joint VP Product and VP Engineering buying motion closes in under 9 months without a CPTO sponsor. **[Viability]** Core TAM track. | Dual-buyer cycle extends to 12-18 months; CAC exceeds est $60K; Year 1 ARR misses; financial pressure forces early exit at compressed multiples. | 8 interviews with AEs experienced in multi-stakeholder SaaS deals. 5 win/loss interviews with former Optimizely customers (closest analog running this motion). Cross-reference sales cycle data from G2 and Gartner Peer Insights reviews. | Evidence that CPTO-led accounts close under 6 months; non-CPTO under 12 months. Week 6. |
| Growth PM has sufficient internal authority to champion a combined platform deal without a CPTO sponsor. **[Desirability + Viability]** Early Adopter track. | Primary champion cannot close budget; deals stall at VP level; early adopter cohort produces no signed contracts; investor case studies absent at month 12. | 10 interviews with Growth PMs and Experimentation Leads at mid-market SaaS (50-500 employees). Probe: have they initiated a software purchase without VP-level sponsorship? What is their capital approval threshold? | 6 of 10 confirm they have closed a $30K+ purchase without VP Engineering co-sign. Week 4. |
| Native cohort integration ships within 12 months post-close without degrading LaunchDarkly's sub-10ms flag evaluation SLA. **[Feasibility]** Both tracks. | First-class integration becomes an API workaround; positioning is marketing fiction; Statsig ships the same integration in 18 months and wins on credibility; customer trust erodes at renewal. | Technical deep-dive with 3 former LaunchDarkly and 3 former Pendo engineers via LinkedIn outreach. Architecture review of event capture pipeline latency vs. relay proxy model. Reference: Harness-Split.io integration post-mortem. | Engineers confirm 12-month timeline without relay proxy refactor. No latency regression precedent from Harness integration. Week 5. |
| LaunchDarkly customer overlap with Pendo is below 15% of the combined installed base. **[Viability]** Core TAM track. | Cross-sell SAM shrinks from est 6,000-9,000 accounts to under 4,000; ARR growth model assumes non-overlapping cohorts that do not exist; deal economics weaken materially. | Customer list overlap analysis required as a due diligence condition. Cross-reference publicly named LaunchDarkly customers (case studies, G2, LinkedIn job postings) against Pendo's named customer list. | Confirmed overlap below 20% in due diligence data room. Week 3 (due diligence milestone). |

**Interview Script: Assumption 1 - Willingness to Pay an Integration Premium**

Conduct as a discovery call with a VP Product or VP Engineering currently using Pendo and LaunchDarkly separately. Do not pitch. Listen for behavioral evidence.

1. Walk me through how your team connects feature delivery data to product usage analytics today. What does that workflow actually look like, step by step?
2. When your flag cohort and your analytics cohort are out of sync, what happens to the experiment results? How do you find out?
3. How much time does your team spend per month reconciling targeting definitions across your flag tool and your analytics tool?
4. What would a world look like where a single cohort definition drove both your rollout targeting and your behavioral measurement in the same session?
5. If that capability existed today in one platform, what would you be willing to pay relative to what you currently spend on both tools combined?
6. What would have to be true for your counterpart (the VP Engineering or VP Product, whichever is not you) to co-sign that purchase?
7. If a third-party connector claimed to solve this today via API, what would it take to trust it with production flag evaluation at scale?

**Sources**

- [Jobs To Be Done (HBR)](https://hbr.org/2016/09/know-your-customers-jobs-to-be-done) - interview script structure informed by JTBD discovery methodology
- [IDEO Desirability/Feasibility/Viability](https://designthinking.ideo.com) - risk classification framework applied to assumption table
- [G2 Optimizely Reviews](https://www.g2.com/products/optimizely/reviews) - proxy source for dual-buyer sales cycle evidence
- [Gartner Peer Insights](https://www.gartner.com/en/peer-insights) - win/loss and sales cycle data for enterprise SaaS
- [Hidden Revenue Leaks: Test Your Assumptions](https://www.linkedin.com/pulse/hidden-revenue-leaks-test-your-assumptions-sean-o-neill/) - assumption testing and behavioral evidence framework
- Prior module outputs (Initial Framing, Market Sizing, ICP, JTBD, Competitive Landscape, Press Release) - assumption and risk identification across all five rows
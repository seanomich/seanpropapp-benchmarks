**NIHITO - Nothing Important Happens In The Office.** These hypotheses must be validated with real prospects and clients, not by internal consensus. The world is full of failed companies with well-built products that the universe did not want. The press release we just wrote is a hypothesis document, not a strategy document. Every claim in it must be tested with real people who would actually pay for this.

**Executive Summary**

This plan validates three assumptions the press release treated as facts: that CTO and CPO buyers co-sponsor a unified deal, that flag-to-analytics correlation pain justifies above-parity pricing, and that Pendo can ship the native integration before Statsig captures mid-market renewals. The Early Adopter track (weeks 1-4) targets mid-market PLG SaaS companies already paying for both products, where consolidation pain is sharpest and cycles move fastest. The Core TAM track (weeks 3-8) tests whether enterprise joint CTO-CPO sponsorship is real or aspirational. If early adopter signal is weak, the $500M+ ARR target built on platform bundling does not hold.

**Track Definitions**

Core TAM: Enterprise SaaS (1,000+ employees) with separate Pendo and LaunchDarkly contracts, dual CTO-CPO buying office, North America and Western Europe.

Early Adopter: Mid-market PLG SaaS (100-999 employees), est 50-200 engineers, already paying for both products separately, VP Product and VP Engineering reporting to a single P&L owner.

**Validation Table**

| Assumption to Test | Risk if Wrong | Validation Approach | Success Criteria and Timeline |
|---|---|---|---|
| CTO and CPO will co-sponsor a single platform deal at a combined contract value. Track: Both. **[Desirability + Viability]** | Entire bundling thesis collapses. Renewal becomes a per-product negotiation; Statsig wins on price alone. | 15 interviews: CTO and CPO pairs at 8 existing Pendo-plus-LaunchDarkly accounts; 7 at non-customer mid-market PLG SaaS. Interview each persona separately, then together. | 60%+ of pairs describe a prior joint purchasing decision or express clear willingness to consolidate under one contract. Weeks 1-4. |
| Buyers will pay 20-40% above two separate contracts for native flag-to-analytics correlation. Track: Both. **[Viability]** | Platform premium does not hold. Bundle reverts to a cost-consolidation story; NRR (Net Revenue Retention) target of 120%+ is unachievable. | Conjoint pricing exercise with 20 CPOs and CTOs. Present three bundles: separate contracts, loosely coupled integration, native shared data model. Capture willingness-to-pay at each tier. | At least 50% select the native integration bundle at a price exceeding the sum of separate contracts. Weeks 2-5. |
| PM self-serve flag controls in the Pendo UI reduce engineering ticket volume and justify a premium. Track: Early Adopter. **[Desirability]** | Feature ships to low adoption. Engineering teams block PM access to flags for safety reasons; the self-serve job is theoretical, not real. | 12 interviews: 6 senior PMs at existing Pendo accounts; 6 at accounts using both products. Ask: "Walk me through the last time you needed a flag changed. What happened?" Do not mention the feature. | 7 of 12 describe engineering-ticket friction unprompted. At least 4 express willingness to pay for self-serve access. Weeks 1-3. |
| Pendo can ship a native flag-to-analytics data model within 12-18 months of close. Track: Core TAM. **[Feasibility]** | Combined platform ships as a loosely coupled integration. Positioning becomes marketing fiction at renewal; churn accelerates as Statsig demonstrates native parity. | Technical scoping with LaunchDarkly and Pendo engineering leads: map event schema conflicts, SDK gaps, real-time streaming latency requirements. Commission an independent engineering estimate before LOI (Letter of Intent) signing. | Independent estimate confirms 12-18 month MVP timeline at current headcount. Top 3 integration blockers identified before deal close. Weeks 1-6. |
| FinTech and regulated SaaS buyers value the combined compliance and audit trail as a differentiated bundle. Track: Core TAM. **[Desirability]** | Regulated-industry beachhead does not materialize. GRC (Governance, Risk, and Compliance) teams block vendor consolidation; the niche is smaller than sized. | 10 interviews: GRC officers and CTOs at financial services SaaS and FinTech companies currently using LaunchDarkly. Focus: how flag changes are audited today, and whether a combined flag-analytics audit trail satisfies a compliance requirement. | 6 of 10 identify a current audit-trail gap in their flag workflow. At least 3 confirm the gap is compliance-driven, not a preference. Weeks 3-7. |

**SAY/DO Gap Note:** Assumptions 1 and 2 rely on stated willingness-to-pay, which overstates actual WTP by 30-50% in B2B research. Behavioral evidence (prior joint purchasing decisions, actual contract consolidation history) outweighs hypothetical responses. Design the Assumption 2 conjoint exercise to force real trade-offs rather than open-ended WTP questions.

**Interview Script: CTO-CPO Co-Sponsorship (Assumption 1)**

This is the most devastating assumption if wrong. Ask each persona separately before any joint conversation.

1. "Walk me through your last significant tooling purchase that involved both engineering and product. Who was in the room and who signed?"
2. "Where does handoff friction between your engineering team and product create the most delays in your release workflow today?"
3. "Have you ever consolidated two separate vendor contracts into one? What drove that decision, and what almost stopped it?"
4. "If your LaunchDarkly contract and your Pendo contract came up for renewal on the same day, what would you do?"
5. "What would have to be true about an integrated platform for you to pay more than you pay today for both products separately?"
6. "What would make you not consolidate, even if the integration worked perfectly?"
7. "Who else would need to be convinced before a joint platform deal could close?"

**Sources**

- [IDEO Desirability/Feasibility/Viability](https://designthinking.ideo.com) - risk classification framework for assumption table
- [Jobs To Be Done](https://hbr.org/2016/09/know-your-customers-jobs-to-be-done) - interview technique for uncovering unprompted pain points
- [Hidden Revenue Leaks](https://www.linkedin.com/pulse/hidden-revenue-leaks-test-your-assumptions-sean-o-neill/) - testing revenue assumptions before committing product roadmap
**NIHITO - Nothing Important Happens In The Office.** These hypotheses MUST be validated with real prospects and clients, not by internal consensus. The world is full of failed companies with well-built products that the universe did not want. The press release we just wrote is a hypothesis document, not a strategy document. Every claim in it must be tested with real people who would actually pay for this.

**Executive summary.** We are validating whether the single asset the deal is priced on actually exists: a consolidated CPTO budget that co-purchases release control and product measurement as one platform, plus the durability of LaunchDarkly's developer trust under Pendo ownership. This matters because the entire consolidation premium collapses if PM and engineering budgets stay structurally separate, leaving an investor underwriting two standalone products at a standalone multiple. We sequence in two tracks: an Early Adopter track first (weeks 1-4), targeting AI/ML platform and DevEx teams with acute, unserved "safe AI rollout plus measured outcome" pain to generate fast PMF signal and case studies; then a Core TAM track (weeks 3-8) testing whether the larger consolidated-buyer business case is behaviorally real, not just attitudinally asserted.

**Top 5 riskiest assumptions**

| Assumption to Test | Risk if Wrong | Validation Approach (who + method) | Success Criteria & Timeline |
|---|---|---|---|
| A single consolidated CPTO / VP Product Ops budget exists and co-purchases both layers at scale. **Core TAM. [Viability + Desirability]** | The deal sells two products to two buyers; consolidation premium evaporates, SOM overstated. This is the load-bearing assumption. | Interview 20-25 CPTOs/VP Product Ops in 200-5,000 FTE software orgs. Pull actual procurement records: who signed Pendo vs LaunchDarkly contracts. Behavioral, not stated-intent. | 8+ orgs show a real single budget line or active consolidation mandate with documented signing authority. Weeks 3-8. |
| Pendo can retain LaunchDarkly's developer trust and SDK reliability post-acquisition. **Both. [Feasibility + Viability]** | Value destruction in the acquired base (the #1 investor risk): churn, not failed cross-sell. Most defensible asset degrades. | Interview 15 LaunchDarkly engineering/platform buyers on acquisition sentiment; interview 5 ex-LaunchDarkly-to-Unleash/GrowthBook switchers on what triggers exit. | <15% state acquisition would prompt evaluation of alternatives; clear list of trust-preserving conditions. Weeks 2-6. |
| AI/ML and DevEx teams have acute, unserved pain for "gate AI feature + measure outcome" they will pay for. **Early Adopter. [Desirability]** | Beachhead is a mirage; no faster path to first wins; core TAM pitch stays unproven. | Interview 15-20 AI/ML platform and DevEx leads. Concept-test a headless flags-as-guardrails + adoption prototype. Observe current DIY glue code in use. | 6+ describe unprompted pain and a live workaround; 3 agree to a paid pilot. Weeks 1-4. |
| Native flag-to-adoption linkage is worth a consolidation premium over a DIY warehouse join. **Core TAM. [Desirability + Viability]** | Differentiation wedge is the contested, commoditizing layer (Statsig/OpenAI, OpenFeature); buyers won't pay up. | Interview 10-15 Growth/Experimentation Leads doing the manual join today. Prototype test vs. their current stack. Probe price against Statsig free tier. | 7+ confirm the manual join is a real cost AND will pay a premium over DIY/Statsig. Weeks 4-8. |
| Account overlap (orgs already running both) is large enough to power near-term cross-sell to est $400-550M ARR. **Core TAM. [Viability]** | SOM planning number is fiction; cross-sell engine stalls; thesis rests on new-logo acquisition Pendo is unproven at. | Match installed-base account lists across both companies (data-room diligence). Validate with 10 shared-account interviews on real cross-buy intent. | Overlap covers a credible path to the SOM range with documented, not assumed, cross-buy appetite. Weeks 3-7. |

**Sequencing note.** Tracks differ, so Early Adopter (assumption 3) runs first to produce evidence and reference pilots that de-risk the harder Core TAM conversations (assumptions 1, 4, 5). The retention test (assumption 2) runs in parallel from week 2 because it gates everything: a failing trust signal changes deal price before any cross-sell math matters. Evidence to date across prior modules is attitudinal (what executives say in interviews), so every test above is designed to surface behavioral proof: signed contracts, switching events, live workarounds, paid pilot commitments. No willingness-to-pay figure should be taken at face value; discount stated WTP and confirm with a pilot or a signature.

**Interview script - Assumption 1 (consolidated CPTO budget)**

The most devastating assumption if wrong. Ask a CPTO / VP Product Operations:

1. Walk me through the last time you bought or renewed a product analytics tool and a feature-management tool. Who owned each budget, and who signed?
2. Are those two line items managed by one person today, or by separate product and engineering leaders? Has that ever changed?
3. Tell me about a moment when the seam between "what engineering released" and "what users did next" actually cost you something. What happened?
4. If a CFO asked you to cut overlapping tooling tomorrow, which tools would be on the table, and who would you need in the room to decide?
5. When you last tried to tie a feature rollout to its adoption or revenue outcome, how did you do it? What broke?
6. If one platform spanned release control and adoption measurement, whose budget would fund it, and what would have to be true for you to consolidate?
7. What would stop you from buying this even if you loved it?

Listen for unprompted consolidation language and a named single budget owner; treat enthusiasm without a budget mechanism as a red flag, not a green light.

Sources
- IDEO Desirability/Feasibility/Viability: https://designthinking.ideo.com - risk-type classification framework
- Jobs To Be Done: https://hbr.org/2016/09/know-your-customers-jobs-to-be-done - interview-script and switching-trigger framing
- Hidden Revenue Leaks (Sean O'Neill): https://www.linkedin.com/pulse/hidden-revenue-leaks-test-your-assumptions-sean-o-neill/ - testing assumptions before pricing
- [Statsig](https://www.statsig.com) - competitive benchmark for the experimentation-overlap WTP test
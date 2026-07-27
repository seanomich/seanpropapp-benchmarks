**NIHITO - Nothing Important Happens In The Office.** These hypotheses MUST be validated with real prospects and clients, not by internal consensus. The world is full of failed companies with well-built products that the universe did not want. The press release we just wrote is a hypothesis document, not a strategy document. Every claim in it must be tested with real people who would actually pay for this.

**Executive summary.** We are validating whether a single buying office (CPO + CTO) will fund one unified build-ship-measure-learn platform, and whether the flag-to-metric attribution loop is differentiated enough to beat Statsig and Amplitude rather than reaching expensive parity. This matters because the entire deal premium rests on cross-persona budget convergence and a defensible connective job, both currently inferential, not validated. The two-track approach sequences Early Adopter validation first (weeks 1-4) inside Pendo's existing mid-market PLG base (already running both flags and analytics, high consolidation pain, short cycles) to generate fast signal and case studies, then Core TAM validation (weeks 3-8) with enterprise CPO/CTO pairs to confirm the larger budget pool that justifies the PE thesis.

**Top 5 riskiest assumptions**

| Assumption to Test | Risk if Wrong | Validation Approach (who + method) | Success Criteria & Timeline |
|---|---|---|---|
| A single buying office (CPO + CTO jointly) will fund and adopt one platform across both personas **[Desirability + Viability]** — Core TAM | Deal collapses to two disconnected ICPs; SOM and cross-sell math fail; premium unjustified | 12-15 paired CPO/CTO interviews at enterprise accounts; ask each separately who controls budget and whether they would co-sign one contract; cross-reference Pendo CRM for account overlap data | ≥40% confirm joint funding intent AND ≥30% verified account overlap; weeks 3-8 |
| Pendo's existing mid-market PLG customers will buy LaunchDarkly cross-sell at attach **[Desirability]** — Early Adopter | Beachhead wedge (est $80-150M) does not materialize; fastest revenue lever fails | 15-20 interviews with current Pendo PLG admins who already use any flag tool; concept test of bundled offer + indicative pricing; analyze existing flag-tool usage in account base | ≥25% express purchase intent at indicative price; ≥3 verbal pilot commitments; weeks 1-4 |
| Flag-to-metric attribution is differentiated vs Statsig/Amplitude, not parity **[Desirability + Feasibility]** — both | Headline differentiator collapses; deal pays premium to match cheaper incumbents | 8-10 interviews with teams who chose Statsig/Amplitude over Pendo (competitor-customer interviews); clickable attribution prototype test; probe whether in-app guidance + delivery is a reason to switch | ≥50% rate unified attribution+guidance as switch-worthy; <30% say "Statsig already does this"; weeks 2-6 |
| Engineers will accept and adopt tooling associated with "PM software" **[Desirability + Feasibility]** — both | CTO buys but daily-active developer use erodes; agentic control-plane moat decays into a dashboard | 10-12 developer/platform-eng interviews; hands-on test of programmatic flag API/SDK/Terraform path with no UI; competitor-customer interviews on why they chose Harness/Split | ≥60% complete flag lifecycle via API without friction; no "this feels like PM software" rejection from ≥half; weeks 2-5 |
| Enterprises will consolidate overlapping contracts at a price that sustains the business **[Viability]** — Core TAM | Consolidation savings pitch is real but compresses combined ARR; flag-layer margin erodes under OSS/free-tier pressure | 10 interviews with finance/procurement sponsors on renewal behavior; analyze OSS (Unleash/Flagsmith) and Statsig free-tier displacement in target accounts; willingness-to-pay probe on bundle | ≥40% confirm they would pay a net premium vs two best-of-breed renewals; quantified savings ≥20%; weeks 4-8 |

Evidence note: all five assumptions currently rest on attitudinal/inferential evidence (internal hypotheses, no validated purchase data). Treat stated intent and stated willingness-to-pay with a skepticism discount; convert the strongest signals into behavioral validation (paid pilots, signed LOIs, live cross-sell offers to the PLG base) before underwriting the SOM. For B2B this is less acute than consumer SAY/DO gaps, but verbal "we'd buy it" still overstates signed-contract behavior; weight pilot commitments and overlap data above interview enthusiasm.

**Interview script — Assumption #1 (single buying office), the most devastating if wrong**

Target: paired CPO/VP Product and CTO/VP Engineering at the same enterprise account. Run separately, then compare.

1. Walk me through the last time your product and engineering orgs bought tooling that touched both teams. Who owned the budget, and how was the decision actually made?
2. Today, who pays for your product analytics, and who pays for your feature-flag/delivery tooling? Are those the same budget line or different ones?
3. When a feature ships and underperforms, how do you currently figure out why, and whose job is that? Where does that break down?
4. If one platform connected release control to product outcomes in a single system, who in your org would need to sign off, and would they fund it jointly or fight over it?
5. What would have to be true for you and your counterpart (CTO/CPO) to co-sign one contract instead of renewing two separately?
6. What is the strongest reason that consolidation would NOT happen at your company, even if the product were excellent?
7. If we built this, who would actually use it day to day, and what would make your engineers reject it?

Probe throughout for revealed behavior (past purchases, current contracts, real renewal dates), not hypothetical enthusiasm. End by asking for a follow-up pilot conversation; a willingness to schedule one is stronger signal than any verbal "yes."

Sources
- IDEO Desirability/Feasibility/Viability: https://designthinking.ideo.com — risk-type classification framework for the assumptions table.
- Jobs To Be Done: https://hbr.org/2016/09/know-your-customers-jobs-to-be-done — basis for the interview script structure and cross-persona buying-job probes.
- Hidden Revenue Leaks (Sean O'Neill): https://www.linkedin.com/pulse/hidden-revenue-leaks-test-your-assumptions-sean-o-neill/ — testing assumptions discipline underpinning the NIHITO framing.
- Assumptions, TAM segments, and persona priorities carried forward from prior Market Sizing, ICP, JTBD, and Competitive modules; all financial and overlap figures remain unverified estimates pending the validation above.
**NIHITO - Nothing Important Happens In The Office.** Every claim in the press release and FAQ is a hypothesis, not a fact. The JTBD module already flagged that Cursor's product fit is strong with engineers (Fit 5) but weak with the people who actually sign the check (CTO, Compliance: Fit 2). That gap must be tested with real prospects, not assumed away by internal confidence in the product.

**Executive Summary:** We are validating whether Cursor can convert enterprise budget-holders, not just enthusiastic engineers, into paying, renewing customers before Microsoft's bundled Copilot Enterprise forecloses the decision by default. This matters because the largest TAM segment (est $2-3B enterprise spend pool, per Market Sizing) is gated by compliance and procurement, not product quality. The plan runs two tracks in parallel: an Early Adopter track (weeks 1-4, mid-market engineering teams already running shadow AI tools) to generate fast proof points and case studies, and a Core TAM track (weeks 3-8, enterprise CTOs and Compliance leads) to test whether the larger business case Cursor and its investors are underwriting is real or aspirational.

**Top 5 Riskiest Assumptions**

| Assumption to Test | Risk if Wrong | Validation Approach | Success Criteria & Timeline |
|---|---|---|---|
| **[Desirability + Viability]** Core TAM. CTOs will approve Cursor as a standing second tool despite Copilot bundled at near-zero marginal cost. | Enterprise segment (largest budget pool) never converts past pilot; PLG motion stalls at team level, growth thesis collapses to SMB only. | 12-15 structured interviews with CTOs/VPs Eng at 200-2000 engineer orgs, including 5 who evaluated and rejected Cursor. Ask what would change a "no." | 60%+ articulate a specific, budgeted reason to run both tools by week 6. |
| **[Feasibility]** Core TAM. Compliance/Security will not block approval despite missing SOC 2 Type II, data residency, and IP indemnification. | Enterprise deals stall in procurement indefinitely regardless of engineering demand; JTBD Fit-2 persona remains a hard veto, not a soft objection. | Interview 8-10 CISOs/procurement leads at target accounts, including ones who blocked or delayed Cursor specifically. Test a mocked compliance one-pager as a concept test. | Identify the minimum certification bar (SOC 2 alone vs. SOC 2 + residency) that unblocks a signature by week 8. |
| **[Desirability]** Both tracks. Engineers will act as internal champions strong enough to overcome procurement's default "no." | Bottom-up PLG engine assumed in Market Sizing/GTM never reaches budget-holder; usage stays free-tier/individual, enterprise ARR thesis fails. | Interview 10 engineers/team leads who tried to expand a Cursor pilot internally; map how far advocacy actually traveled up the org before stalling. | Evidence of at least 3 real escalations reaching a budget-holder conversation, not just usage growth. |
| **[Desirability + Feasibility]** Early Adopter. Mid-market teams (50-500 eng) trust autonomous cross-repo agent changes beyond a bounded pilot into daily merge workflows. | Core PMF claim (multi-step agent execution) doesn't survive contact with real production risk tolerance; case studies used for Core TAM pitch are unrepresentative. | Direct interviews plus usage-log analysis with 8-10 existing mid-market Pro/Business accounts; ask what code categories they still exclude from agent mode. | 5+ accounts report agent-authored PRs merged without manual rewrite in >50% of attempts by week 4. |
| **[Viability]** Both tracks. $20/mo Prosumer willingness-to-pay holds as Copilot's free tier and OSS extensions (Continue/Cline) improve. | PLG funnel's unit economics erode from the bottom, undercutting the "individual to enterprise" growth pattern Cursor's GTM depends on. | Analyze existing conversion/churn data (trial-to-paid, downgrade triggers) plus 8 exit interviews with lapsed Pro users who switched to free alternatives. | Churn attributable to price (not feature gaps) stays under 15% of cancellations through week 8. |

**Sequencing:** Weeks 1-4 run the Early Adopter track (rows 3 and 4, plus prosumer churn analysis) using existing Pro/Business accounts, since this data is fastest to access and lowest cost to collect. Weeks 3-8 run the Core TAM track (rows 1 and 2) in parallel once the Early Adopter evidence produces a stronger pitch to bring into enterprise conversations. Row 5 spans both and starts immediately, since usage data already exists.

**Interview Script (for the #1 assumption: compliance/procurement veto risk)**

This is the assumption most devastating if wrong, since it gates the entire enterprise TAM and cannot be worked around by engineering enthusiasm alone.

1. Walk me through the last time your organization approved (or rejected) a new developer tool that touches source code. Who was in that decision?
2. What specifically would disqualify Cursor today, independent of how engineers feel about it?
3. If Cursor had SOC 2 Type II tomorrow but not data residency, would that change the outcome? Why or why not?
4. Tell me about the last vendor security review that took longer than expected. What caused the delay?
5. How does your organization currently handle the fact that engineers may already be using AI coding tools without formal approval?
6. If you rejected Cursor (or a similar tool) previously, what happened after the rejection? Did engineers stop using it?
7. What would you need to see, in writing, to bring this back to your CTO as a "yes" next quarter?

**Sources**
- HBR, Jobs To Be Done framework: https://hbr.org/2016/09/know-your-customers-jobs-to-be-done - interview structuring for gatekeeper JTBD validation
- IDEO Desirability/Feasibility/Viability: https://designthinking.ideo.com - risk classification framework applied to assumption table
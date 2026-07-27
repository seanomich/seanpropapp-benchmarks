**NIHITO - Nothing Important Happens In The Office.** These hypotheses MUST be validated with real prospects and clients, not by internal consensus. The world is full of failed companies with well-built products that the universe did not want. The press release we just wrote is a hypothesis document, not a strategy document. Every claim in it must be tested with real people who would actually pay for this.

**Executive Summary**

This plan validates three existential bets underlying the Cursor investment thesis: that mid-market and enterprise engineering leaders will pay at scale rather than tolerate individual licenses, that Security/IT gatekeepers will approve Cursor alongside or instead of Copilot Enterprise, and that Composer agent mode is reliable enough to anchor the forward ARR story. The two-track approach sequences Early Adopter validation (startup/SMB CTOs, weeks 1-4) first to generate case studies and fast product-market-fit signal, then runs Core TAM validation (mid-market VP Engineering and IT Security, weeks 3-8) in parallel to confirm whether the enterprise revenue engine is real. If early adopter signal is weak, the Core TAM pitch has no evidentiary base.

**Core TAM Track:** Mid-market engineering teams (200-2,000 developers) and enterprise IT/Security gatekeepers. These are the $50K-200K annual deal sizes that justify the ARR growth thesis and the exit multiple.

**Early Adopter Track:** Startup and SMB CTOs (10-200 engineers) where PLG adoption is already observable, switching costs are lowest, and ROI is most immediately measurable.

**Top 5 Assumptions to Validate**

| Assumption to Test | Risk if Wrong | Validation Approach | Success Criteria and Timeline |
|---|---|---|---|
| Mid-market VPs of Engineering champion a top-down Business-tier contract after individual PLG adoption starts. **[Desirability + Viability]** Both tracks. | PLG stalls at individual licenses; enterprise revenue engine never activates; ARR growth plateaus below $300M. | 15 interviews: VP Engineering at companies with 5+ active Pro users and no Business contract. Ask what prevented upgrade. Include 5 interviews where Copilot Enterprise is already deployed. | 8 of 15 confirm active internal push for company-wide rollout, blocked only by compliance or procurement - not by lack of perceived value. Weeks 3-6. |
| Enterprise IT Security and Procurement approve Cursor alongside Copilot Enterprise in regulated-industry tech companies. **[Desirability + Feasibility]** Core TAM. | Security gatekeeper blocks deployment; enterprise SAM collapses to SMB only; exit multiple compresses to 10-15x. | 10 interviews with IT Security leads at companies that blocked or delayed Cursor. Supplement with 5 interviews at companies that approved both tools. Review SOC 2 and data processing documentation against enterprise legal standards. | 6 of 10 identify a specific, solvable gap (audit logs, data residency, SSO) rather than a categorical objection. One enterprise approval case study documented by week 8. |
| Composer agent mode is reliable enough that Senior Engineers trust it for production multi-file tasks without reviewing every output. **[Feasibility]** Both tracks. | Core differentiation claim fails; Cursor becomes an expensive Copilot substitute; NRR target above 120% is unachievable if daily active usage stagnates post-onboarding. | Structured usability test with 20 Senior Engineers: 5 real multi-file tasks each, measure error rate, rollback rate, and unsolicited trust statements. Compare against Copilot baseline on identical tasks. | Average task completion without manual correction exceeds 70%; rollback rate below 15%; 15 of 20 engineers state intent to use Composer in next sprint unprompted. Weeks 1-4. |
| Startup and SMB CTOs can quantify Cursor delivery improvement within 30 days and will document it. **[Desirability + Viability]** Early Adopter. | No quantifiable ROI case study exists to anchor mid-market pitch; PLG-to-enterprise conversion narrative collapses; CFO objection remains unanswerable. | 10 interviews with CTOs at active Business-tier accounts (3-12 months post-deployment). Request PR throughput, deployment frequency, and new-hire ramp data. | 7 of 10 cite a specific, measurable output change within 30-60 days. At least 3 willing to be named in a case study. Weeks 2-5. |
| Individual developers converting from free to Pro ($20/month) do so because of codebase-indexed multi-file context, not Tab autocomplete alone. **[Desirability]** Early Adopter. | Core architectural differentiator is irrelevant to conversion; Cursor's moat is a better autocomplete UI that Copilot or Windsurf can replicate; premium features cannot justify Business-tier pricing. | 20 exit-survey responses from Pro converters intercepted at payment confirmation. 10 follow-up 20-minute interviews. Ask: "Describe the specific moment you decided to pay." | 12 of 20 explicitly cite multi-file context, Composer, or codebase chat as the conversion trigger - not Tab completion. Weeks 1-3. |

**Interview Script: VP Engineering, Top-Down Contract Conversion**

This is the assumption most devastating if wrong. It is the difference between a $150-200M ARR business and a $500M+ one. These questions are designed to surface revealed preference, not stated intent.

1. Walk me through how AI coding tools got onto your team's radar. What happened first, and who initiated it?
2. You have developers using Cursor individually. What would need to be true for you to sign a company-wide Business contract today?
3. If you had to explain to your CFO why Cursor is worth paying for at the team level, what evidence would you reach for?
4. What happened the last time you evaluated switching off Copilot, or adding a second tool alongside it?
5. What does your IT Security or Procurement team require before approving a developer tool that sends code to an external API?
6. If Cursor could show you one data point that would make this decision straightforward, what would it be?
7. What would have to go wrong in the next six months for you to remove Cursor from your team's workflow entirely?

**Sources**

- [IDEO Desirability/Feasibility/Viability](https://designthinking.ideo.com) - framework applied to risk classification in assumption table
- [Hidden Revenue Leaks](https://www.linkedin.com/pulse/hidden-revenue-leaks-test-your-assumptions-sean-o-neill/) - assumption testing methodology applied to validation design
- [Jobs To Be Done - HBR](https://hbr.org/2016/09/know-your-customers-jobs-to-be-done) - JTBD framing applied to interview script question sequencing
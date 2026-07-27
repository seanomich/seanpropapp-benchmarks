**NIHITO - Nothing Important Happens In The Office.** These hypotheses must be validated with real prospects and clients, not internal consensus. The world is full of failed companies with well-built products the market did not want. The press release we just wrote is a hypothesis document, not a strategy document. Every claim in it must be tested with real people who would actually pay for this.

**Executive Summary**

We are validating three interlocked bets: VP Engineering funds a standalone AI IDE without a board-ready ROI dashboard; enterprise IT approves Cursor before it matches GitHub Copilot Enterprise's compliance posture; and the behavioral data flywheel is a real and buildable moat, not investor narrative. Wrong on any one of these compresses the exit multiple from 10-15x to 6-8x or worse. The two-track approach runs early adopter validation (AI/ML engineers at Series B-D companies, weeks 1-4) to generate fast product-market fit signal, then core TAM validation (VP Engineering and IT/Procurement at 100-500 engineer orgs, weeks 3-8) to confirm the enterprise revenue thesis.

**Validation Tracks**

**Core TAM:** VP Engineering/CTO and Enterprise IT at software product companies with 100-500 engineers in North America and Western Europe. These are the contract values that underwrite the PE investment case.

**Early Adopter:** AI/ML engineers and senior software engineers at Series B-D growth companies. Highest pain intensity, lowest switching cost, fastest path to initial case studies.

| Assumption to Test | Risk if Wrong | Validation Approach | Success Criteria and Timeline |
|---|---|---|---|
| VP Engineering approves Cursor on developer adoption signal alone, without a built-in productivity analytics dashboard. Core TAM. **[Desirability]** | Cursor stays prosumer-ceilinged at $240/year; enterprise conversion stalls; exit multiple compresses to 6-8x | 15 VP Eng/CTO interviews at 50-500 engineer software companies. Ask: what evidence triggered your last AI tooling approval? Probe: is organic adoption sufficient without metrics? | 8 of 15 VPs confirm organic adoption is a sufficient buying trigger, or surface specific metrics Cursor can build to close the gap. Weeks 1-4. |
| Enterprise IT approves under current Business-tier privacy posture before Cursor achieves SOC 2 Type II and IP indemnification parity with GitHub Copilot Enterprise. Core TAM. **[Desirability + Feasibility]** | Fortune 500 procurement blocked; 90-day legal reviews add unpredictable friction; Cursor loses on compliance default even when product quality wins | 10 IT Security/Procurement interviews at 200+ engineer organizations, including 3 who chose GitHub Copilot over Cursor. Map exact compliance blockers by industry and company size. | Identify the minimum compliance checklist that unblocks 80% of target enterprise accounts; confirm whether SOC 2 and indemnification are binary blockers or scoring criteria. Weeks 2-5. |
| AI/ML engineers will not defect to Claude Code or terminal-native agentic tools as those mature, even while Cursor's programmatic agentic API remains limited. Early Adopter and Core TAM. **[Desirability]** | Highest-ARPU segment fragments across tools; Cursor reduced to a syntax layer; ARPU ceiling drops; differentiation narrative weakens at the investor level | 20 AI/ML engineer interviews plus 3 live task-comparison sessions: Cursor vs. Claude Code on a real ML pipeline task. Observe behavior directly; do not rely on stated preference. | 70%+ rate Cursor meaningfully superior on multi-file ML tasks; fewer than 30% report daily active use of Claude Code or terminal-native tools. Weeks 1-4. |
| PLG-to-enterprise conversion is commercially significant: a material share of individual Pro subscribers convert to Business-tier team contracts within 12 months. Core TAM. **[Viability]** | Growth engine is prosumer volume only; CAC/LTV ratios do not support direct sales investment; enterprise contract narrative overstated in the investment thesis | Cohort analysis of Cursor subscription data: Pro-to-Business conversion rate, time-to-convert, churn by tier. Supplement with 10 interviews of VPs who converted individual users to Business contracts. | Pro-to-Business conversion rate of 15%+ within 12 months, with average team size of 8+ seats at conversion. Confirms PLG motion is enterprise-viable. Weeks 2-6. |
| The behavioral data flywheel is buildable before Windsurf achieves comparable scale under OpenAI: Cursor can close the model retraining loop on session data within 18 months. Core TAM. **[Feasibility + Viability]** | Cursor remains a thin interface layer over commodity models; moat claim fails PE technical due diligence; exit multiple and competitive defensibility both compress | Technical deep-dive with Cursor engineering leadership on current MLOps investment and retraining cadence. External ML systems expert review. Benchmark against Windsurf and GitHub Copilot public disclosures. | Cursor demonstrates an active retraining loop with measurable AI quality improvements attributable to proprietary session data, on a milestone-driven roadmap: a verified engineering fact, not a narrative. Weeks 4-8. |

**Interview Script: VP Engineering Buying Trigger (Assumption 1 - Most Devastating if Wrong)**

If VP Engineering cannot approve without an ROI analytics dashboard Cursor does not yet have, the PLG-to-enterprise motion fails and the enterprise revenue narrative collapses with it.

1. Walk me through the last time you approved a new AI tool for your whole engineering team. What evidence did you need before saying yes?
2. Have engineers on your team ever started paying for a tool individually before IT approved it? What happened next?
3. If 20% of your engineers were already paying out of pocket for a tool, would that alone be enough to standardize the team on it? What else would you need?
4. What would you need to show your CEO or CFO to justify $40 per seat per month across 80 engineers?
5. What would make you decline to standardize, even if your engineers loved the tool?
6. How do you currently measure engineering productivity, and what would a meaningful improvement look like to you?
7. How did GitHub Copilot sell to your team, and what did it get right or wrong in how it justified the spend?

**Sources**

- [IDEO Desirability/Feasibility/Viability Framework](https://designthinking.ideo.com) - three-category risk classification applied to each assumption
- [Jobs To Be Done - HBR](https://hbr.org/2016/09/know-your-customers-jobs-to-be-done) - interview script design anchored in JTBD principles
- [Hidden Revenue Leaks - Sean O'Neill](https://www.linkedin.com/pulse/hidden-revenue-leaks-test-your-assumptions-sean-o-neill/) - assumption testing methodology and SAY/DO gap awareness applied to validation approach design
- Prior modules (ICP, JTBD, Competitive Landscape, Press Release Internal FAQ) - risk identification, persona definitions, and validation prioritization throughout
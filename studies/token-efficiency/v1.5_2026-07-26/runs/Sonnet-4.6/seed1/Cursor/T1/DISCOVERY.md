**NIHITO - Nothing Important Happens In The Office.** These hypotheses MUST be validated with real prospects and clients, not by internal consensus. The world is full of failed companies with well-built products that the universe did not want. The press release we just wrote is a hypothesis document, not a strategy document. Every claim in it must be tested with real people who would actually pay for this.

**Executive Summary**

This plan validates five load-bearing assumptions from the press release FAQ before they become investor-facing claims. The $9B valuation depends on two things that remain unproven: enterprise teams choosing Cursor over bundled Copilot, and gross margin holding as inference costs scale. The plan runs two parallel tracks - Early Adopter validation (Staff SWEs and AI/Agentic Builders, weeks 1–4) to confirm PLG-to-team conversion dynamics, followed by Core TAM validation (CTO and DevEx Lead buyers at 200+ engineer orgs, weeks 3–8) to test whether the enterprise business case survives procurement scrutiny. Early adopter signal builds the case studies and behavioral evidence needed to make Core TAM conversations credible.

**Validation Plan**

| Assumption to Test | Risk if Wrong | Validation Approach (who + method) | Success Criteria and Timeline |
|---|---|---|---|
| Enterprise teams will pay $20–$39/seat for Cursor when Copilot is free or bundled in Microsoft contracts. Track: Core TAM. **[Desirability + Viability]** | Cursor is capped at prosumer ARR; $9B valuation requires enterprise thesis; exit multiple collapses to 8–10x without it. | 15 interviews: CTOs and VP Eng at 200–2,000-engineer orgs currently using Copilot. Probe actual switching consideration, not stated intent. Supplement with win/loss analysis of any enterprise deals closed to date. | 8 of 15 interviewees name a specific trigger for dual-tool spend. At least 3 pilot commitments within 60 days. Weeks 3–8. |
| The 35% ship rate improvement holds across diverse production codebases, not just controlled pilot conditions. Track: Both. **[Desirability]** | Primary investor headline metric is uncredentialed; PR cycle time claims collapse under due diligence; NRR expansion assumptions overstate actual retention behavior. | Instrument 5 existing customers across diverse stacks (legacy monolith, microservices, greenfield). Measure PR cycle time before and after over 8 weeks. Behavioral data only, no self-report surveys. | Median PR cycle time reduction above 20% across all 5 cohorts. Results documented and shareable with investors. Weeks 2–6. |
| Team-context network effects compound with usage rather than plateauing after initial codebase indexing. Track: Both. **[Desirability + Feasibility]** | Retention curves flatten; NRR falls below 110%; expansion from team to org-wide deployment stalls; moat narrative collapses at the asset level. | Cohort analysis of existing customers: measure session depth, context hit rate, and seat expansion at 30, 60, 90, and 180 days post-adoption. Cross-reference with churn records. | Measurable improvement in context quality and seat expansion rate between 30-day and 90-day cohorts. Weeks 1–4 (data pull). |
| Gross margin is sustainable at scale as inference pass-through costs to Anthropic and OpenAI grow with usage. Track: Both. **[Viability + Feasibility]** | Unit economics invert at enterprise scale; Cursor becomes volume arbitrage, not software; PE exit story requires structural margin clarity before any deal process opens. | Internal: model current inference cost per seat per month across Pro and Business tiers. External: interview 5 AI-native SaaS operators who have navigated model pricing negotiation at scale. | Gross margin floor confirmed by tier (target: 60%+ at steady state). Sensitivity model showing margin behavior if Anthropic raises prices 30%. Weeks 1–3. |
| The enterprise security and governance gap (SOC 2 Type II, SSO, audit logs) can close within 12–18 months on current resourcing. Track: Core TAM. **[Feasibility]** | Enterprise sales motion cannot launch; Sarah Lindqvist case study is an outlier; regulated industries remain blocked; ARR growth ceiling persists below exit-grade multiples. | 10 DevEx and Dev Platform Lead interviews at 500+ engineer companies. Questions: specific required controls, procurement timeline once controls exist, who owns the final approval decision. | Clear requirements list from 10+ enterprise security buyers. At least one letter of intent from a 200+ seat account contingent on named control delivery. Weeks 3–8. |

**Interview Script: Assumption 1 (Enterprise WTP vs. Copilot Bundling)**

Persona: CTO or VP Engineering at a 200+ engineer company currently evaluating or using GitHub Copilot.

1. Walk me through how your team currently uses AI tools in the development workflow, and who drove that decision.
2. What specific engineering bottleneck are you most trying to solve in the next 12 months?
3. If Copilot is already included in your Microsoft contract, what would need to be true for you to budget separately for a different tool?
4. How do you measure engineering output today? Is PR cycle time or ship rate a KPI you actually track and report?
5. What would it take to run a structured 60-day pilot, and what would success look like to you?
6. Who else in your organization would need to approve a spend like this, and what is their primary concern?
7. If we returned in 90 days with instrumented data from five comparable companies showing a 25% PR cycle time reduction, would that be sufficient evidence to move forward?

**SAY/DO Gap Note:** Questions 3, 5, and 7 are attitudinal (stated intent). For each positive response, ask the interviewee to describe the last developer tooling vendor they actually switched to and what that decision process looked like in practice. Do not treat enthusiasm as purchase intent. Stated willingness-to-pay should be discounted 30–50% until a signed pilot or LOI exists.

**Sources**

- [IDEO Desirability, Feasibility, Viability](https://designthinking.ideo.com) - Risk classification framework applied to each assumption
- [Jobs To Be Done (HBR)](https://hbr.org/2016/09/know-your-customers-jobs-to-be-done) - Persona and switching trigger structure informing interview script design
- [Hidden Revenue Leaks (Sean O'Neill)](https://www.linkedin.com/pulse/hidden-revenue-leaks-test-your-assumptions-sean-o-neill/) - Assumption testing discipline and the framing of unvalidated claims as revenue risk
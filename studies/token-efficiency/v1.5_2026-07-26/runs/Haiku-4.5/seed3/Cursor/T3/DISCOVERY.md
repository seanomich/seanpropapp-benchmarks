**NIHITO - Nothing Important Happens In The Office.** These hypotheses MUST be validated with real prospects and clients, not by internal consensus. The world is full of failed companies with well-built products that the universe did not want. The press release we just wrote is a hypothesis document, not a strategy document. Every claim in it must be tested with real people who would actually pay for this.

**Executive Summary**

Cursor's proposition rests on three untested claims: (1) 20-30% velocity gains persist beyond novelty adoption, (2) enterprise buyers prioritize developer velocity over governance and compliance, and (3) exclusive model partnerships are achievable and defensible against VS Code and JetBrains consolidation. This Discovery & Validation Plan sequences two tracks—Early Adopter validation (weeks 1-4: freelancers, startup CTOs, senior engineers) to build quick velocity evidence and retention proof, followed by Core TAM validation (weeks 3-8: enterprise VPs, mid-market CTOs) to confirm whether the $150-250M enterprise opportunity is real or blocked by governance-first buying. The two-track approach de-risks the business model sequentially: if early adopters churn at 20%+ or fail to sustain velocity claims, core TAM validation would be premature; if enterprise buyers dismiss velocity as secondary to compliance infrastructure, the scaling thesis collapses and positions Cursor as a high-velocity SMB/freelancer tool, not a platform company.

**Top 5 Riskiest Assumptions**

| Assumption to Test | Risk if Wrong | Validation Approach | Success Criteria & Timeline |
|-------|-------|-------|-------|
| **20-30% velocity gains persist beyond 3-month honeymoon [Early Adopter + Core TAM] [Desirability]** | Adoption sustains 30-day trial but churns 50%+ at 90-day renewal; product is novelty, not platform. Annual churn 20%+ breaks revenue model. | Interview 30+ power users (>30 days active, >5 commits/week); analyze internal Cursor churn by cohort (0-30d, 31-90d, 90d+). Ask: "Has velocity improvement stayed stable or degraded since month 2?" | 60%+ of 90-day users report sustained velocity gains with concrete examples. Churn <12% in 90-180d window. Week 3 completion. |
| **Enterprise VPs prioritize velocity over governance/compliance [Core TAM only] [Desirability + Viability]** | Enterprise TAM ($150-250M) inaccessible without SSO, audit logs, FedRAMP. Cursor defaults to SMB; enterprise scaling requires 12-18mo compliance rebuild, compresses SOM. | Interview 15 enterprise decision-makers (VP/Director Eng, Security); run buy-vs-build scoring (velocity vs. compliance must-haves). Ask procurement's role in veto. | 8+ of 15 confirm velocity as primary driver; governance is secondary/roadmap-solvable. Absence of SSO does not block POC. Weeks 4-6. |
| **Exclusive/preferred model partnerships defensible by 2027 [Both] [Feasibility + Viability]** | Partnerships are commodity; VS Code achieves UX parity in 18 months. Cursor becomes thin UI layer; defensibility erodes; pricing pressure arrives; CAC/LTV breaks. | Interview 5-10 model provider product/partnerships leads (via investor network); assess exclusivity appetite, roadmap prioritization. Survey 10 customers: would exclusivity increase switching costs? | Confirm model provider willingness to exclude competitors by Q4 2025. 60%+ of customers cite partnership exclusivity as defensibility driver. Model provider roadmap excludes first-party IDE by 2027. Weeks 2-4. |
| **Freemium-to-paid conversion sustains 3-5% with <12% churn [Both] [Viability]** | Conversion flatlines at 1-2% or churn exceeds 20%. Revenue ceiling $40-60M, not $120-200M Year 2 target. LTV/CAC falls below 3:1; growth capital insufficient. | Analyze Cursor's internal freemium funnel (sign-up to active to paid); cross-reference cohort retention by segment. Interview 50 non-converting freemium users: pricing, features, or friction? Benchmark vs. VS Code pricing data. | Confirm 2.5-5% paid conversion sustained 6+ months; annual churn <15%; LTV/CAC ≥3:1 for freelancer and SMB. $20/mo not a barrier for high-velocity users. Weeks 2-4. |
| **Codebase understanding + APIs sufficient for AI/ML segment without separate platform [Early Adopter, then Core TAM] [Feasibility + Desirability]** | Advanced workflows (testing, refactoring, large systems, agent integration) fail without stable APIs. $50-100M agent TAM unowned; architects/DevOps churn after trial. | Interview 20 AI/ML engineers and platform/DevOps roles; validate: does single-editor UX block workflows? Would stable code APIs (context export, AST access, edit hooks) unlock integration? Prototype with 5 beta customers. | 60%+ confirm API limitation for agent workflows; stable APIs would unlock 12+ month retention. Platform/DevOps segment shows 2-3x engagement if CI/CD embed available. Weeks 4-6 (concurrent prototype). |

**Interview Script - Assumption #1 (Velocity Persistence)**

This is the foundation of the entire value proposition. If this fails, the business model collapses.

**Objective**: Determine whether 20-30% velocity gains sustain beyond the 90-day novelty window or represent temporary excitement that erodes with familiarity.

**Respondents**: 15-20 power users with >60 days active use and >2000 edits.

**Questions**:

1. "Walk me through a specific task you've built in the last month. How is your process different today (with Cursor) vs. six months ago? Be concrete about time and output quality."

2. "Do you use Cursor for everything, or do you reach for VS Code/JetBrains for specific tasks? What triggers the switch?"

3. "Have the improvements you saw in month 1 stayed the same, improved, or degraded? Give me specific examples."

4. "If Cursor raised prices to $40/month or introduced rate limits, would you drop it? At what price point does savings no longer justify cost?"

5. "What would make you switch back to VS Code? What would Cursor need to do to keep you if a competitor matched the speed claims?"

6. "Tell me about a time Cursor gave you wrong or harmful code. How did you catch it? Did that change your trust level?"

**Success signal**: 60%+ report sustained or improving velocity in months 2-3 with specific examples. Cost-per-completed-task stable or improved. No one reports "the honeymoon is over."

**Failure signal**: Majority report velocity decay by month 3, safety concerns override speed, or task-specific usage pattern shows Cursor is a "burst productivity" tool, not a platform.

**Sources**

- Sean O'Neill, "Hidden Revenue Leaks: Test Your Assumptions": https://www.linkedin.com/pulse/hidden-revenue-leaks-test-your-assumptions-sean-o-neill/ - Validation framework for unit economics and assumption testing
- Sean O'Neill, "Build vs Buy": https://www.linkedin.com/pulse/build-vs-buy-make-beer-taste-better-sean-o-neill/ - Competitive threat and defensibility assessment
- Competitive Landscape module (prior): Model provider partnerships and VS Code/JetBrains timeline projections
- Market Sizing & TAM module (prior): TAM segmentation and early adopter identification
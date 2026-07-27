**NIHITO - Nothing Important Happens In The Office.** These hypotheses MUST be validated with real prospects and clients, not by internal consensus. The world is full of failed companies with well-built products that the universe did not want. The press release we just wrote is a hypothesis document, not a strategy document. Every claim in it must be tested with real people who would actually pay for this.

**EXECUTIVE SUMMARY**

Cursor's core thesis rests on a two-track validation: (1) Does organizational ROI (hiring avoidance plus code review velocity) actually drive VP Engineering budget decisions, or is Cursor functionally a faster-coding feature competing against $10/month Copilot? (2) Can early-adopter signal from CTOs and senior developers generate proof points and case studies that de-risk the core TAM pitch before pursuing enterprise compliance builds (18-24 months, capital-intensive)? This plan sequences fast wins with individual developers and early-stage tech founders (weeks 1-4) to build NPS and churn baseline, then immediately tests organizational ROI claims with SMB/mid-market VPs of Engineering (weeks 3-8) to validate the $5-15K/year team licensing thesis before committing resources to the 18-month enterprise hardening roadmap.

**VALIDATION TRACKS**

**Early Adopter Track (Weeks 1-4):** CTO/Founder personas with 5-15 engineers, Series A-C stage, high pain intensity, lowest friction to purchase

**Core TAM Track (Weeks 3-8):** VP Engineering in SMB/mid-market with 20-50 engineers, $10-50K discretionary budget, Series B-D maturity

| **Assumption to Test** | **Risk if Wrong** | **Validation Approach** | **Success Criteria & Timeline** |
|---|---|---|---|
| **Organizational ROI (hiring-vs-velocity tradeoff) drives budget decisions, not IDE speed [Desirability]** | If VP Eng cannot measure or prioritize hiring efficiency, value prop collapses to commodity "faster coding." Willingness-to-pay drops from $5-15K to $50-500/year. Revenue thesis broken. | 10-15 VP Eng interviews (SMB/mid-market); 5 interviews with Copilot customers (ask why they don't upgrade to Pro). Probe JTBD around hiring bottleneck, not feature speed. Contrast stated intent vs. budget behavior (have they paid for code tools?). | By week 4: 70%+ cite hiring or PR review time as top 2 pain drivers. 3+ spontaneous mentions of review bottleneck delaying ship. If "IDE speed" is primary lever, downgrade to commodity positioning. |
| **SMB/mid-market will pay $5-15K/year team licensing vs. staying on Copilot ($120/year) [Viability]** | Price elasticity tighter than assumed. CAC/LTV breaks. Pricing must drop to $20-30/seat or CAC must fall via free tier. Lose $150-200M revenue opportunity. | Conjoint analysis with 8-10 finance/engineering leaders. Test willingness-to-pay at $20/seat/yr, $50/seat/yr, $100/seat/yr for 20-person team. Ask actual Copilot spend (is <50% adoption baseline realistic?). | By week 6: 50%+ willing to pay $50+/seat/yr for team licensing. If <30%, pricing thesis fails. Validate that Copilot is actually adopted and paid for (not free competitor anchor). |
| **Codebase indexing at 10M+ LOC delivers measurable 20-30% PR cycle reduction [Desirability + Feasibility]** | If gains are <10% or latency is poor, core differentiation vs. Copilot evaporates. Features become commoditized; pricing power erodes; moat assumption collapses. | 2-week pilot with 5-8 engineering teams: measure PR review cycle time (git logs baseline); code quality metrics (test pass rate); refactoring speed. Track indexing latency (target <2 sec for 5M LOC) and accuracy (>80% relevant suggestions). | By week 5: 60%+ of pilots report 15%+ cycle reduction. <2 sec latency. >80% indexing accuracy. If gains <10%, re-architecture required (6+ months, budget impact). |
| **Free-to-paid conversion is 3-5% within 90 days; SMB team licensing pipeline exists [Viability]** | If conversion is 1-2%, CAC/LTV ratio breaks. Unit economics compress. Freemium model fails without price cut or marketing spend increase (both lower profitability). | Analyze current Cursor cohort data: free-to-Pro conversion by 90 days; segment by team size (1 vs. 5 vs. 20 engineers). Benchmark against Copilot/Codeium public adoption. Interview 20 free users on upgrade barriers (price, features, habit). | By week 4: Visible conversion data. If >3% trending up, thesis holds. If <2%, flag material risk. Identify fastest-converting segment (CTOs > SMB > enterprise) and prioritize GTM accordingly. |
| **SOC 2 Type II, audit logging, VPC achievable within 9-12 months without killing margins (<65% gross margin) [Feasibility + Viability]** | If enterprise compliance requires 50+ hires or >$20M capex, margins collapse below 50%. $75-150M ARR target unrealistic without massive capital raise. Enterprise expansion delays 2+ years (handed to Copilot/JetBrains). | Detailed roadmap scoping with product/engineering: cost estimate for SOC 2 (consulting, internal ops), audit logging infrastructure (data retention, query latency), VPC deployment (infrastructure, support). Benchmark against JetBrains (18-month hardening) and Codeium claims. | By week 6: Engineering confirms SOC 2 feasible <$2M, 6-9 months. Audit logging reuses existing pipeline (no new platform). If scope >18 months or >$5M, flag as enterprise delay. Confirm gross margin stays >65% with enterprise CAC included. |

**INTERVIEW SCRIPT FOR ASSUMPTION #1 (Organizational ROI Buying Lever)**

1. **Tell me about your last 3 engineer hires. How long did each take to be productive without pair programming? Where was the bottleneck - code review, onboarding, something else?**

2. **What does code review look like today - who does it, how long, how often does it block merge-to-master?**

3. **If you could cut code review time by 30%, would you hire fewer engineers, ship faster, or do something else?**
   - *Listen for hiring avoidance (strong signal) vs. velocity (weak signal; suggests feature framing, not ROI)*

4. **Are you paying for GitHub Copilot today? If yes, how much per developer per year, and what's actual adoption?**

5. **If Cursor saved you one senior engineer equivalent per 15 developers (in review time and mentoring), at what price per year would that justify company-wide adoption?**
   - *Calculate: 25-person team, 1 engineer saved = $250K/year salary. If willingness-to-pay is <$1K/year, ROI math fails.*

6. **What compliance, integration, or feature gaps would block you from switching your team off individual Copilot?**

7. **If Cursor cost $50/seat/year and guaranteed 20% PR cycle reduction, would you run a 4-week pilot?**

**DECISION GATES**

If organizational ROI is NOT the buying lever: downshift to community/virality GTM (lower CAC, lower ARPU).

If pricing sensitivity is 50%+ lower than assumed: reduce team pricing to $30/seat or shift to consumption model.

If codebase indexing gains are <10%: halt enterprise roadmap; focus on Copilot feature parity.

If free-to-paid conversion is <1.5%: raise CAC via sales or pivot to bottom-up Slack/GitHub integration.

If SOC 2 is unfeasible in <12 months: remove enterprise from 2026-2027 roadmap; pursue acqui-hire strategy with Copilot instead.

**Sources**

- IDEO Design Thinking methodology (Desirability-Feasibility-Viability framework): https://designthinking.ideo.com
- Sean O'Neill, "Hidden Revenue Leaks": https://www.linkedin.com/pulse/hidden-revenue-leaks-test-your-assumptions-sean-o-neill/ (testing assumptions, SAY/DO gap validation)
- Kano Model (feature prioritization): https://en.wikipedia.org/wiki/Kano_model
- GitHub Copilot pricing: https://github.com/features/copilot
- Codeium: https://codeium.com
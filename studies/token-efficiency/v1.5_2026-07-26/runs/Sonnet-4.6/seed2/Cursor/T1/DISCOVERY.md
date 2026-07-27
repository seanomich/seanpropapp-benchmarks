**NIHITO - Nothing Important Happens In The Office.** These hypotheses must be validated with real prospects and clients, not by internal consensus. The world is full of failed companies with well-built products that the universe did not want. The press release we just wrote is a hypothesis document, not a strategy document. Every claim in it must be tested with real people who would actually pay for this.

**Validation Plan Executive Summary**

This plan tests whether Cursor's enterprise proposition - cloud-secure AI coding with measurable throughput gains - is real enough to justify the $3-4B regulated enterprise TAM and support a $2-4B ARR exit thesis. Three press release assumptions are primary targets: enterprise cloud acceptance, PLG-to-contract conversion, and Background Agent consumption demand. The plan runs two tracks: Early Adopter (PLG-converted SMB teams, weeks 1-4) to generate fast behavioral signal on productivity claims, and Core TAM (enterprise CTO/IT/Security, weeks 3-8) to confirm large-deal viability. Evidence from early adopter interviews directly informs enterprise objection handling before the sales cycle opens.

**Early Adopter Track:** PLG-converted teams, 5-50 engineers, active Cursor Pro users, SMB SaaS. Higher pain intensity, lower procurement friction, faster signal. Primary focus: actual usage patterns, seat expansion behavior, organic team adoption.

**Core TAM Track:** Mid-market to enterprise, 50-500+ engineers, CTO/VP Eng plus IT/Security. Slower cycle; answers enterprise conversion and deal-size questions that drive the investment thesis.

| Assumption to Test | Risk if Wrong | Validation Approach | Success Criteria and Timeline |
|---|---|---|---|
| Enterprise engineering teams accept cloud inference with SOC 2 and privacy controls rather than requiring on-prem deployment. **[Desirability + Feasibility]** Core TAM. | Entire $3-4B regulated enterprise TAM stays locked. Cursor ceiling compresses to $1-1.5B PLG ARR. | 15 interviews with IT/Security leaders at fintech, healthcare, and Series C-D SaaS (50-500 engineers). Include 5 who rejected a prior AI tool for security reasons. Involve procurement where accessible. | 8 of 15 confirm cloud controls meet policy without on-prem. Fewer than 3 cite on-prem as a non-negotiable blocker. Complete by week 6. |
| CTOs at mid-market firms commit $200K-2M+ enterprise contracts based on bottom-up PLG adoption without a formal vendor evaluation. **[Viability]** Core TAM. | Enterprise CAC balloons. Field sales required earlier than planned. Revenue stalls at PLG ceiling without formal procurement motion. | 10 interviews with CTOs/VP Eng at firms with 50-200 active Cursor Pro seats. Map path from individual adoption to team approval. Debrief one live procurement cycle if accessible. | 6 of 10 confirm PLG adoption triggered a formal budget conversation within 90 days. At least 3 have converted or are in active procurement. Complete by week 5. |
| Background Agent is reliable enough today for platform engineering teams to embed in production internal developer portals. **[Feasibility]** Both tracks. | Consumption revenue thesis fails. Platform engineers route directly to Anthropic or OpenAI APIs, bypassing Cursor. Highest-value cohort lost before enterprise lock-in. | 8 interviews with DevOps/Platform engineers actively using Background Agent. Supplement with GitHub and Reddit analysis on reliability complaints. Run 3 structured task-completion tests on representative codebases. | 5 of 8 rate Background Agent reliability above 4/5 for production tasks. Fewer than 2 cite reliability as reason to prefer direct API access. Complete by week 4. |
| PR throughput gains of 40-60% replicate independently in enterprise codebases, not just greenfield or small repos. **[Desirability]** Early Adopter first, then Core TAM. | Productivity claim collapses under enterprise scrutiny. No independent benchmark means no enterprise procurement. Microsoft Copilot claims parity by default. | Commission independent 30-day measurement with 3-5 early adopter teams (20-50 engineers each). Track PRs merged, review cycle time, and lines reviewed per engineer before and after. | Minimum 2 of 5 teams show 30%+ measurable PR throughput improvement from independently collected data. At least one result publishable as a named case study. Complete by week 8. |
| Net Dollar Retention at the Business tier is above 120%, driven by seat expansion and conversion to larger contracts. **[Viability]** Core TAM. | The business is a churn machine, not a compounding revenue engine. Enterprise conversion story loses credibility. PE multiple compresses from 15x to 8-10x. | Internal cohort analysis of Business-tier accounts by start date. Supplement with 8 interviews of churned Business accounts to identify exit triggers. | Cohort data shows 90-day NRR above 115% for Business-tier accounts started before Q3 2024. Churn interviews surface 2-3 addressable exit triggers. Internal data complete by week 3; interviews by week 6. |

**Interview Script - Enterprise Cloud Data Controls (Assumption 1)**

This assumption gates $3-4B of TAM. Use with IT/Security leaders and CTOs at regulated mid-market firms.

1. Walk me through the last time your team evaluated an AI coding tool and it did not clear security review. What specifically failed?
2. When you think about code and context leaving your environment to an external AI provider, what is the actual risk you are managing: regulatory, IP, reputational, or something else?
3. If a vendor offered SOC 2 Type II, encryption in transit and at rest, and a contractual guarantee of no training on your data, would that clear your current policy, or is on-premises inference a hard requirement today regardless of controls?
4. Who beyond IT and Security holds veto power over this decision inside your organization?
5. Have you seen peer companies in your sector clear an AI coding tool through compliance? What did they do differently?
6. What would it take to pilot a cloud-based AI coding tool in a sandboxed, non-production environment on a 30-day basis?
7. If I showed you independently measured throughput results from a comparable firm in your sector, how much weight would that carry in your internal approval process?

**Sources**

- [IDEO Design Thinking: Desirability, Feasibility, Viability](https://designthinking.ideo.com) - DFV framework applied to assumption classification
- [Hidden Revenue Leaks: Test Your Assumptions](https://www.linkedin.com/pulse/hidden-revenue-leaks-test-your-assumptions-sean-o-neill/) - assumption testing methodology and revenue risk framing
- [Jobs To Be Done - HBR](https://hbr.org/2016/09/know-your-customers-jobs-to-be-done) - interview design for JTBD-grounded discovery questions
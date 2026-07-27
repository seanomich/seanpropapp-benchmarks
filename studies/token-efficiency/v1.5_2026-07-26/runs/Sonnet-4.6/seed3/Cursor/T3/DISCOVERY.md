**NIHITO - Nothing Important Happens In The Office.** These hypotheses MUST be validated with real prospects and clients, not by internal consensus. The world is full of failed companies with well-built products that the universe did not want. The press release we just wrote is a hypothesis document, not a strategy document. Every claim in it must be tested with real people who would actually pay for this.

**Executive Summary**

This plan validates whether Cursor can transition from a product-led growth (PLG) success into an enterprise-grade platform that justifies a $9.25B valuation. The two highest-stakes unknowns are: whether Engineering Managers will actively champion Cursor through enterprise procurement (not just use it individually), and whether the Composer multi-file edge survives Microsoft's response window long enough to lock in enterprise ARR. The Early Adopter track (growth-stage SaaS, 50-200 devs) runs weeks 1-4 to generate fast signal and replicable case studies; the Core TAM track (mid-market and enterprise, 200-5,000 devs) runs weeks 3-8 to confirm the larger ARR thesis. Both tracks must converge before any Series D or PE exit process.

**Validation Tracks**

**Core TAM:** Mid-market and enterprise engineering organizations (200-5,000 devs); VP Eng, CTO, CISO as economic buyers; est $200K+ ACV; the ARR pool that justifies an infrastructure-tier valuation multiple.

**Early Adopter:** Growth-stage SaaS startups (50-200 devs, post-Series B); Engineering Manager as buyer and daily user; already self-expensing Cursor Pro; lower procurement friction, faster signal.

**Top 5 Assumptions to Validate**

| Assumption to Test | Risk if Wrong | Validation Approach | Success Criteria and Timeline |
|--------------------|---------------|---------------------|-------------------------------|
| Engineering Managers will actively champion Cursor through enterprise procurement - not just use it individually. **[Desirability]** Both tracks. | PLG stalls at the procurement gate. Enterprise ARR never materializes. Cursor remains a prosumer tool. $9.25B valuation becomes indefensible. | 15 interviews with EMs at mid-market SaaS who converted individual use to team contracts. Probe what triggered procurement engagement and what nearly killed it. | 10+ EMs describe an unprompted decision to bring Cursor to procurement. Conversion story is replicable, not accidental. Weeks 1-4. |
| Cursor's Composer multi-file advantage will remain durable for 12-18 months before Microsoft closes the gap. **[Feasibility + Viability]** Core TAM. | Primary switching trigger evaporates. Sales motion collapses mid-cycle. Existing seats at churn risk if Copilot ships parity. | 10 engineering leaders at Microsoft-heavy orgs. Track Copilot Workspace beta access, GitHub Changelog, and developer conference roadmap announcements in parallel. | Fewer than 30% of interviewees believe Copilot will match Composer within 12 months. Copilot Workspace beta shows a meaningful, observable gap in multi-file orchestration. Weeks 1-6. |
| SOC 2 Type II plus privacy mode will resolve the CISO deal-stall at enterprise accounts above 200 seats. **[Feasibility]** Core TAM. | Enterprise deals stall indefinitely at security review. CISO becomes a permanent blocker rather than a manageable gatekeeper. | 10 CISO and InfoSec leader interviews at enterprise SaaS and fintech. Map their actual security checklist - not what vendors claim satisfies it. Test against a simulated shadow IT audit. | 7 of 10 CISOs confirm SOC 2 Type II plus privacy mode clears their internal risk scoring threshold. Identify remaining gaps for FedRAMP and HIPAA tracks. Weeks 2-6. |
| Enterprise teams will standardize on Cursor now rather than wait 12-18 months for Microsoft to close the feature gap via M365 bundles. **[Desirability]** Core TAM. | Deal pipeline freezes. Enterprise ARR stalls precisely when Cursor needs scale to justify valuation. Cursor loses the compounding lock-in window. | 8-10 VP Eng interviews at orgs currently on a Microsoft Enterprise Agreement with Copilot included. Probe the "wait and see" vs. "act now" decision logic and what would shift it. | 6 of 10 VP Eng articulate a switching cost or urgency that overrides M365 bundle inertia. No more than 2 of 10 say they are simply waiting for Microsoft. Weeks 2-5. |
| Cursor can sustain gross margins above 70% at scale despite model inference costs and potential provider pricing shifts. **[Viability]** Core TAM. | PE exit thesis collapses. Infrastructure-tier valuation multiples require infrastructure-tier margins. SaaS comps at 60% margins imply a materially lower exit. | Internal finance diligence track: CFO interviews. External benchmarking via public AWS, Anthropic, and OpenAI inference pricing. Review any accessible Anysphere investor disclosures. | Internal confirmation that gross margin trajectory exceeds 70% at est $400-500M ARR. Inference cost per active session declining quarter over quarter. Weeks 4-8. |

**Interview Script: Engineering Manager Championship (Assumption 1)**

This is the most devastating assumption if wrong - without EM championship, the PLG-to-enterprise conversion breaks entirely. Use these questions verbatim in discovery calls with Engineering Managers who have team-level Cursor usage.

1. Walk me through how your team ended up using Cursor - was that a decision you made, or did it start with individual engineers buying their own licenses?
2. At what point, if ever, did you bring it to procurement or to your manager? What triggered that conversation?
3. What nearly stopped that conversation from happening? What would have killed it entirely?
4. How did you justify the spend to your VP Eng or CFO? What data did you use, and what do you wish you had?
5. If GitHub Copilot were included at no extra cost in your existing Microsoft agreement starting tomorrow, what would you actually do?
6. What would Cursor need to prove or deliver for you to confidently expand it to your full engineering organization?
7. If you were advising Cursor on what would make you a more confident internal champion, what would you tell them?

**Sources**

- [IDEO Desirability/Feasibility/Viability Framework](https://designthinking.ideo.com) - risk classification applied across all five assumptions
- [Jobs To Be Done - HBR](https://hbr.org/2016/09/know-your-customers-jobs-to-be-done) - switching trigger framing used in interview script design
- [Hidden Revenue Leaks - Sean O'Neill](https://www.linkedin.com/pulse/hidden-revenue-leaks-test-your-assumptions-sean-o-neill/) - assumption testing methodology and risk sequencing logic
- Prior modules (ICP, JTBD, Competitive Landscape, Press Release FAQ) - risk prioritization, persona sequencing, and assumption identification
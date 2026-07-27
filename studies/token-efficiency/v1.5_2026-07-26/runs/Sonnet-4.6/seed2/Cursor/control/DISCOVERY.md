**NIHITO - Nothing Important Happens In The Office.** These hypotheses MUST be validated with real prospects and clients, not by internal consensus. The world is full of failed companies with well-built products that the universe did not want. The press release we just wrote is a hypothesis document, not a strategy document. Every claim in it must be tested with real people who would actually pay for this.

**Executive Summary**

This plan validates Cursor's single most consequential unresolved question: whether individual developer adoption converts to enterprise contracts at rates that justify a $9.9B valuation. Five assumptions are stress-tested across two tracks - Early Adopter (Series B-D SaaS and fintech companies where GitHub Copilot has already underdelivered, weeks 1-4) and Core TAM (enterprise engineering organizations with 1,000+ developers, weeks 3-8). Early adopter validation produces the reference case evidence that makes the Core TAM pitch credible rather than speculative. Without it, the enterprise growth story is a hypothesis dressed in a press release.

**Two Validation Tracks**

**Core TAM track:** Enterprise engineering organizations (1,000+ developers), VP Engineering and CTO budget owners, $500K+ deal potential. Central question: is the est $5B enterprise spend pool genuinely accessible given Microsoft bundle inertia and compliance requirements?

**Early Adopter track:** Series B-D SaaS and fintech companies, 50-500 engineers, US or UK, where a Copilot pilot has already underdelivered. Higher pain intensity, shorter procurement cycle, weaker Microsoft dependency, faster signal on product-market fit.

**Top 5 Assumptions to Validate**

| Assumption to Test | Risk if Wrong | Validation Approach | Success Criteria & Timeline |
|---|---|---|---|
| Individual adoption creates internal champions who pull enterprise procurement. Track: Both. **[Desirability + Viability]** | PLG-to-enterprise conversion fails; $9.9B valuation requires $500M+ ARR only enterprise contracts can deliver. Revenue stalls at a prosumer ceiling. | Interview 20 VP Engineering buyers at companies where Cursor has 10+ individual users. Ask: did individual usage trigger a procurement evaluation? What blocked or enabled it? Include stalled evaluations. Weeks 1-4. | 60%+ confirm a formal procurement conversation triggered by individual adoption, without IT security as a terminal blocker. |
| Codebase intelligence compounds over time - context persists across sessions and improves with team tenure. Track: Both. **[Desirability + Feasibility]** | The moat claim collapses in technical sales conversations. Positioning built on compounding intelligence becomes a liability when sophisticated buyers test it. Premium pricing is indefensible. | Architecture audit: confirm cross-session index persistence (not per-query rebuild). Supplement with 10 senior engineer interviews asking whether Cursor feels meaningfully smarter at month 3 vs. day 1. Weeks 1-3. | Architecture confirms persistent cross-session indexing. At least 7 of 10 engineers report qualitatively faster onboarding to complex tasks after 60+ days of team use. |
| Enterprise buyers will evaluate Cursor despite Microsoft M365 Copilot bundle inertia. Track: Core TAM. **[Desirability]** | Available enterprise SAM (serviceable addressable market) compresses if IT procurement defaults to Copilot as an M365 line item before Cursor closes its compliance gap. Core TAM thesis breaks. | Interview 15 IT Procurement Leads and CTOs at enterprises currently on M365 Copilot. Ask: what conditions would trigger an alternative evaluation? Who owns that decision? What is the switching trigger? Weeks 3-6. | At least 5 of 15 identify a realistic switching trigger Cursor can address within 12 months: ROI dashboards, compliance certification, or a measurable throughput delta with evidence. |
| Enterprise compliance gap (SSO, audit logs, data residency, SOC 2) is closable before Microsoft consolidates the market. Track: Core TAM. **[Feasibility + Viability]** | Enterprise procurement stalls permanently at IT security review. PLG-to-enterprise conversion never fires at scale. The est $5B spend pool remains inaccessible regardless of developer advocacy. | Audit Cursor's current compliance documentation against 10 target enterprise procurement checklists. Interview 5 IT Security leads who have evaluated or blocked a Cursor deployment. Weeks 2-5. | Cursor satisfies 80%+ of enterprise procurement security checklist items today or within 6 months. At least 3 of 5 security leads identify a solvable path, not a structural blocker. |
| Gross margin is sustainable at enterprise scale given inference costs on third-party model APIs. Track: Both. **[Viability]** | Cursor is a low-margin distribution business. At sub-50% gross margin, the valuation multiple is indefensible and the exit story requires a proprietary model layer that does not yet exist. | Financial due diligence: request inference cost per user per month by plan tier. Model margin at $40/user/month under three scenarios: current scale, 10x scale, and with proprietary fine-tuned models. Weeks 1-2. | Gross margin exceeds 60% at current scale, or a credible engineering roadmap to 70%+ within 24 months via model fine-tuning is confirmed with evidence beyond marketing claims. |

**Interview Script - Assumption 1 (PLG-to-Enterprise Conversion)**

Target respondents: VP Engineering and CTO buyers at companies where 10 or more individual developers already use Cursor.

1. How did Cursor first come up inside your organization, and who raised it with you?
2. Walk me through what happened after you first heard about it from your team. What did you do next?
3. What would have to be true for you to put Cursor on a formal procurement shortlist? What does that process look like at your company?
4. What would make you say no immediately, regardless of what your engineering team wanted?
5. Have you had a conversation with your IT security or legal team about Cursor yet? What came out of it?
6. If Cursor were solving the same problem as GitHub Copilot but demonstrably better - how does that compete with the fact that Copilot is already inside your M365 agreement?
7. What would a vendor need to show you in 30 days to earn a 90-day paid pilot?

**Sources**

- [IDEO Desirability/Feasibility/Viability framework](https://designthinking.ideo.com) - risk type classification applied across all five assumptions
- [Hidden Revenue Leaks - Sean O'Neill](https://www.linkedin.com/pulse/hidden-revenue-leaks-test-your-assumptions-sean-o-neill/) - assumption testing methodology and the gap between stated pain and actual procurement behavior
- Prior module outputs (ICP, JTBD, Competitive Landscape, Press Release Internal FAQ) - risk identification, persona selection, and enterprise compliance gap diagnosis
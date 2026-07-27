**NIHITO - Nothing Important Happens In The Office.** These hypotheses MUST be validated with real prospects and clients, not internal consensus. The world is full of well-built products the market did not want. The press release we just wrote is a hypothesis document, not a strategy document, and every claim in it needs testing with people who would actually pay.

**Executive Summary:** This plan validates whether Cursor's enterprise revenue thesis (agentic quality justifies displacing bundled Copilot) is real, or whether the business is durably capped as a strong prosumer/mid-market product. That distinction determines the exit narrative and multiple. The two-track approach sequences Early Adopter validation (mid-market Engineering Managers, Platform/DevOps engineers) in weeks 1-4 to generate fast signal and case studies, then uses that evidence to run Core TAM validation (enterprise VP Eng/CTO buyers) in weeks 3-8, where the actual budget-optics objection gets tested directly against real procurement conversations.

**Top 5 Riskiest Assumptions**

| Assumption to Test | Risk if Wrong | Validation Approach | Success Criteria & Timeline |
|---|---|---|---|
| Enterprise buyers will pay a premium over bundled Copilot for agentic quality alone. **[Core TAM] [Desirability]** | Enterprise revenue ceiling caps at incremental land-and-expand; exit story shifts from platform to tool vendor comps. | 12-15 structured interviews with VP Eng/CTO at target accounts nearing Copilot renewal, plus 5 interviews with buyers who evaluated Cursor and chose Copilot. Behavioral: pull actual win/loss data from sales, not survey intent. | 60%+ of interviewed buyers cite a specific, measurable ROI trigger (not general enthusiasm) they would act on within one renewal cycle. Weeks 3-8. |
| The budget-optics problem can be overcome with pilot productivity data alone. **[Core TAM] [Viability]** | Sales cycles stall indefinitely at the procurement-simplicity objection regardless of product quality; CAC assumptions in the TAM model are wrong. | Run 3-5 live 90-day pilots with mid-market accounts approaching renewal; track actual budget-approval outcomes, not stated intent. Interview the CFO/procurement stakeholder, not just the technical champion. | At least 3 of 5 pilots convert to paid Business licenses within 90 days of pilot completion. Weeks 4-10. |
| Platform/DevOps engineers will adopt Cursor's agent surface once mature, rather than defaulting permanently to Claude Code or Codex CLI. **[Both] [Feasibility + Desirability]** | Cursor stays absent from the CI/CD layer where infra defaults get set; this persona actively steers rest of org toward competitors. | 8-10 interviews with Platform/DevOps engineers currently scripting against Claude Code/Codex; concept-test a documented Cursor CLI/API spec for reaction. Prioritize current users of competitor CLIs over Cursor's own base. | 50%+ say they would switch primary CI/CD agent tooling to Cursor given feature parity; document specific reliability bar required. Weeks 1-6. |
| Mid-market Engineering Managers will self-fund pilots and convert fast enough to be the credible early-adopter beachhead. **[Early Adopter] [Desirability]** | GTM sequencing assumption breaks; no fast case studies exist to de-risk the enterprise pitch, slowing the whole funnel. | 10-12 interviews with Engineering Managers at 10-500 dev companies; analyze actual self-serve-to-team-license conversion data from existing Pro users (behavioral, not stated intent). | Median self-serve-to-team-license conversion under 30 days for at least 40% of sampled accounts. Weeks 1-4. |
| Rising inference costs will not erode gross margin faster than enterprise mix shift improves ACV. **[Core TAM] [Viability]** | Underwriting a platform-company multiple on a business whose margin structure resembles a reseller; materially changes exit math. | Analyze usage-based cost trends across Pro vs Business tiers using internal telemetry (if accessible) and public model API pricing trends; interview finance/ops leadership on current blended margin trajectory. | Gross margin on Business tier holds flat or improves quarter-over-quarter as enterprise mix grows. Weeks 2-8. |

Attitudinal risk flag: nearly all buyer-facing evidence gathered here (stated willingness to pay, stated intent to switch) is attitudinal until backed by actual pilot conversion or win/loss data. Apply a skepticism discount to any stated premium-pricing tolerance; treat only signed pilots, renewed contracts, and observed CLI adoption as confirming evidence.

**Interview Script, Assumption #1 (most devastating if wrong): Enterprise buyers will pay a premium over bundled Copilot**

1. Walk me through your last AI coding tool renewal or evaluation decision, start to finish. Who was in the room?
2. What would have to be true for you to recommend swapping out a bundled tool for a paid alternative?
3. Tell me about a time your team's velocity was blocked by tooling limitations. What did you do about it?
4. How do you currently measure whether an AI coding tool is paying for itself?
5. If a competitor tool measurably cut refactor time in half, what internal process would you need to go through to act on that?
6. What's the hardest objection you'd expect from your CFO or procurement team if you proposed adding a second paid coding tool?
7. What would make you walk away from a pilot, even if the product worked well?

**Sources**

- Jobs To Be Done: https://hbr.org/2016/09/know-your-customers-jobs-to-be-done - interview script structure and JTBD-to-trigger mapping
**Will developers actively switch models per task type, or standardize on one model for consistency?**

**Why It Matters**

If developers default to a single model, Cursor's core differentiation and 20-30% cost savings evaporate. Multi-model routing becomes overhead, not value.

**How to Answer It**

Deploy observability in production to measure actual switching frequency by user cohort over first 30-60 days; cross-reference with developer interviews on task-type rationale.

**Current Best Guess**

Evidence is mixed. Stated preference favors optionality; adoption data from competing multi-model tools shows 60-70% standardize on one model within 2-4 weeks, suggesting passive preference rather than active switching behavior.

**Will Copilot integrate Claude API and achieve feature parity within 12-18 months?**

**Why It Matters**

Cursor's moat rests on UX advantage and multi-model optionality. If Microsoft matches both within 12-15 months, differentiation window closes before Cursor scales to mid-market. Valuation compresses 2-3x.

**How to Answer It**

Track GitHub public roadmap, investor calls, and engineering hiring signals. Interview Copilot users on timeline expectations. Monitor Claude API adoption rate in GitHub products.

**Current Best Guess**

Likely within 12 months. Microsoft has incentive and engineering capacity. Timeline risk is higher than Cursor team acknowledges.

**Will 20-30% cost savings materialize in pilots, or actual savings be 10-15% after onboarding friction?**

**Why It Matters**

Enterprise GTM viability hinges on proven ROI. If actual savings are 10-15%, payback extends from 6-9 to 12-15 months, stalling procurement. CTO enthusiasm withers.

**How to Answer It**

Execute 3-5 concurrent pilots with teams 50-300 engineers, measuring (current Copilot + provisioning overhead) vs. (Cursor + API costs + training). Publish independent results, not testimonials.

**Current Best Guess**

Estimates suggest 15-20%, but evidence is thin. Individual cost delta is clear; team-scale savings depend on volume discounts and unvalidated assumption that multi-model switching optimizes spend.

**Can Cursor compete when Copilot is already bundled into Microsoft enterprise contracts?**

**Why It Matters**

If bundled Copilot creates structural lock-in at zero marginal cost, Cursor cannot penetrate enterprise despite superior UX or cost. TAM shrinks 30-50%. Enterprise revenue ceiling becomes unrealistic.

**How to Answer It**

Interview 8-10 CTOs at mid-market (100-500 engineers) on: bundled vs. standalone Copilot status, negotiating flexibility on Microsoft contracts, minimum cost threshold to justify switching, switching cost estimates.

**Current Best Guess**

Bundling is real structural threat. However, est 40-50% of mid-market have procurement flexibility and may evaluate alternatives if savings proof is strong and switching cost is low. Large enterprise has least flexibility.

**Will agents reach 30%+ adoption within 24-36 months, forcing Cursor to pivot from IDE to agentic platform?**

**Why It Matters**

If agents handle 30-40% of code work by 2027, IDE positioning becomes obsolete. Agents will call raw APIs, not launch Cursor UI. Cursor's moat evaporates. Survival requires agentic platform pivot *before* inflection. Delay of 12 months converts strategic risk to existential threat.

**How to Answer It**

Engage Devin, OpenAI Operator, Anthropic Computer Use teams on integration expectations. Will agents depend on IDE state APIs or call raw LLMs? Timeline to production and 10%+ adoption? Simultaneously monitor agent adoption in H2 2026 for inflection signal (15-20% penetration).

**Current Best Guess**

Agents will handle 25-40% routine tasks within 24 months. Adoption inflection (10-15% threshold) may arrive faster than Cursor's API roadmap supports. Timing mismatch is biggest strategic risk.

**Top 5 Action Items (Next 30 Days)**

**Execute 3-5 concurrent cost-savings pilots and independently validate 15-20% reduction.**

**Owner:** VP Product / Solutions Engineering

**Why Now:** Enterprise GTM credibility depends on this proof point. Primary sales enabler for next quarter.

**Success Metric:** 70%+ of teams hit 15-20% cost reduction within 30 days (current Copilot + admin vs. Cursor + API + onboarding amortization). Publish methodology. Recruit 3 reference customers.

**Dependency:** None. Outcomes feed Actions 3, 5.

**Track Copilot roadmap and confirm/refute 12-month Claude API integration timeline.**

**Owner:** VP Product / Strategy

**Why Now:** Window of differentiation is finite. Accurate timeline drives investment thesis (bull: 18+ months; bear: 9-12 months).

**Success Metric:** Competitive intelligence brief with GitHub roadmap, 4-6 user interviews, hiring analysis, timeline estimate with ±6-month confidence band.

**Dependency:** Informs investor narrative and product sequencing.

**Conduct CTO procurement reality check on Copilot bundling and switching barriers.**

**Owner:** VP Sales / Enterprise Strategy

**Why Now:** Determines whether mid-market is viable beachhead or mirage. Gates enterprise GTM investment.

**Success Metric:** Interview 8-10 CTOs (100-500 engineers) on bundled status, negotiating flexibility, cost savings threshold. Threshold for viability: 50%+ have flexibility or cost mandate.

**Dependency:** Guides pilot team selection (Action 1).

**Deploy observability to measure actual model-switching behavior.**

**Owner:** VP Product / Engineering

**Why Now:** Core assumption—developers switch models by task—is untested. Only credible validation before Series B/C.

**Success Metric:** Dashboard by day 14. By day 30: 40%+ switch 2+ times weekly (validates) OR 70%+ standardize on one model within 2 weeks (invalidates). Supporting developer interviews on rationale.

**Dependency:** Prerequisite for Actions 1, 2, 5.

**Engage agentic tool developers on integration surface and platform requirements.**

**Owner:** VP Product / Strategy

**Why Now:** Agents will dominate by 2027. IDE moat is vulnerable if agents call raw APIs. Must pivot to platform before adoption inflection.

**Success Metric:** Conversations with Devin, OpenAI Operator, Anthropic on: IDE state APIs vs. raw calls, production timeline, 10%+ adoption threshold, platform requirements. Conclusion: API roadmap credible by Q2 2026 OR agents disintermediate IDE.

**Dependency:** Determines long-term thesis (bull: Cursor owns agentic orchestration; bear: agents bypass IDE).
The gap between Cursor's June 2028 vision and current reality is maturity and proof, not core capabilities. Cursor has the IDE advantage (multi-file reasoning, native UX) but lacks defensible proof that developers switch from Copilot's 1M+ installed base, lacks team-level productivity analytics, and lacks published agent orchestration APIs. The critical path: (1) prove >20% team velocity lift via analytics by Q4 2026, (2) ship production-grade agent APIs by Q2 2027, (3) establish 200k+ paid users + 40%+ trial-to-paid conversion before June 2027, or face commoditization when Microsoft embeds agents natively in VS Code.

**Minimum Sellable Product (v1)**

- Multi-file reasoning in VS Code (core speed claim)
- Cursor Teams with seat management + 3-4 productivity metrics (time to first PR, code quality delta, review cycle time)
- Agent orchestration API (even basic; read-only) for agentic tool builders
- Freemium + Pro ($20/mo) + Teams ($50k/year floor)
- Developer-led growth motion
- Excludes: enterprise compliance (SOC 2, on-prem), advanced fine-tuning, JetBrains support, operating system vision (testing, deployment, multi-model)

**Effort & Risk for Critical Gaps**

**Team productivity analytics** - Effort: M (4-6 months). Risk: If >20% velocity delta and >30% review cycle reduction don't materialize, teams won't perceive ROI. Pricing ceiling collapses to $500-800/team/year vs $50k+ target. Without this, v1 launches as "IDE + admin," defensibility weakens.

**Agent orchestration APIs** - Effort: L (8-12 months production-grade). Risk: Without APIs, Cursor is an IDE (TAM shrinks 25-30%); with APIs, it's a platform that agentic tool builders depend on. If not published by Q4 2026, emerging high-ARPU segment builds on OpenAI/Anthropic platforms instead. Moat becomes IDE intimacy only (eroding as Microsoft embeds agents).

**Developer switching at scale** - Effort: M (30-50 interviews, trial analytics, Copilot defector research). Risk: Early-adopter conversion (30-40%) differs sharply from mainstream (likely 10-15%). Copilot's bundling + Microsoft brand may be sticky despite faster IDE. Growth hits 80-100k ceiling; can't reach $20-30M ARR.

**Enterprise bottoms-up motion** - Effort: M (sales collateral, champion playbook, deal closing). Risk: Enterprise procurement = 6-18 months per deal. If CAC exceeds $5k or deal size dips below $50k, unit economics break. Without this, market remains individual + startup; mid-market expansion deferred to v2+, by which time Microsoft dominates.

**What's Non-Negotiable for v1:**
- Multi-file reasoning + codebase context
- Cursor Teams (basic)
- 3-4 core productivity metrics
- Agent API foundation
- Freemium + Pro pricing
- Developer-led growth playbook

**What We Cut from v1:**
- Operating system vision (testing, deployment, compliance, multi-model orchestration) - defer to v2/v3
- Enterprise compliance (SOC 2, audit logs, on-prem deployment)
- Advanced agent fine-tuning UI - ship API, defer UI
- JetBrains support
- Sophisticated team analytics (start basic, expand post-launch)

**Gray Zone (team decision):**
- How much team analytics detail in v1 vs v1.5 (basic metrics are enough to launch; advanced dashboards can follow)
- Agent API surface area (v0 read-only vs full mutation) - start narrow, expand post-feedback

**Gap Analysis Summary**

| Press Release Claim | Current Reality | Gap Severity | Action Required |
|---|---|---|---|
| 3-4 weeks faster/quarter; 50-eng equivalency | Individual speed unproven at org scale; no team velocity dashboard | Critical | Land 20+ orgs in blind trial; validate 20%+ velocity + quality delta by Q4 2026 |
| 2M developers, 200k+ teams, $20-30M ARR by 2029 | Unclear current base; estimate <50-100k paying users | Critical | Hit 200k+ paid users by June 2027 or exit window closes vs Copilot embedding |
| Agent orchestration platform, published APIs | Early design; no production APIs shipped | Critical | Ship v0 APIs by Q4 2026; production-grade by Q2 2027; agentic builders depend on this timeline |
| Bottoms-up enterprise adoption | Cursor Teams nascent; no enterprise sales motion, no SOC 2 | Major | Prove bottoms-up 40%+ trial→$50k deal within 90 days; defer full enterprise motion to v2 |

**Viability (IDEO Framework)**

Desirability: Proven (early adopters prefer Cursor). Feasibility: On track (multi-file reasoning exists; analytics + APIs buildable in 12 months). Viability: At risk. Defensibility vs Copilot unproven at scale. Microsoft competitive timeline tightening. Unit economics hinge on team adoption + API lock-in before June 2027.

**Bottom line:** Ship v1 by Q2 2026. Defensibility is execution velocity. If Cursor proves 20%+ team velocity delta, ships stable agent APIs, and hits 200k+ users before June 2027, exit window widens (acquisition, IPO). If execution slips past Q3 2027, Microsoft's competitive move collapses pricing power and moat.
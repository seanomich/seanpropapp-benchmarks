**Gap Executive Summary**

The Future Press Release describes a platform where a flag flip instantly segments behavioral analytics in real time - a technically ambitious claim that does not exist today and requires a shared identity layer, unified event schema, and new ingestion architecture, all built post-close. The gap is structural: Pendo and LaunchDarkly are separate products with separate data models, separate GTM motions, and separate buyer personas. The critical path runs through three sequential gates: close at a price that preserves exit math, build shared identity within 4-6 months, and win at least one named joint customer before Statsig captures mid-market mindshare. Miss any gate and the result is a roll-up priced as a platform, with the multiple compression consequences the Elevator Pitches module quantified (8-12x vs. 5-7x).

**Minimum Sellable Product**

The MSP is a bundled contract covering both products, priced 15-20% below separate renewals, with SSO and flag state exposed as a filterable dimension in Pendo analytics within 5 minutes of a flag change (directionally credible, not fully real-time). Target: 10-15 overlap accounts where both products are already deployed.

- **In:** SSO, bundled pricing, flag state as a Pendo segment filter (near-real-time), joint onboarding, combined audit log export
- **Out:** Real-time cohort generation (<30 seconds), unified experimentation UI, engineering-led new logo motion, MCP agent APIs, unified product navigation

The commercial logic: overlap accounts have already paid separately; the incremental ask is "renew together at a discount," not "buy something new."

**Effort and Risk for Critical Gaps**

Applying IDEO's Desirability/Feasibility/Viability lens to the three critical gaps:

**Shared identity layer + unified event schema** (XL; Feasibility). Risk: divergent user ID models require non-trivial mapping; lossy transformation breaks retroactive queries. Without it: flag-state cohorts never materialize; Statsig wins on architecture. Cannot be cut from v2 - it is the thesis.

**Engineering sales motion** (L; Viability + Desirability). Risk: Pendo GTM is PM-oriented; CTO/DevOps buyers require separate ICs, comp plans, and technical discovery process. Harness and Statsig own this buyer today. Without it: Year 2 cross-sell ($25-50M ARR target) is unachievable. Can launch MSP without it via overlap-account renewals only; cannot scale past them.

**Bundled pricing and single contract** (S; Viability). Risk: RevOps alignment and billing system changes. Low technical risk; purely operational. Non-negotiable for MSP.

**Non-Negotiable, Cut, and Gray Zone**

**Non-Negotiable for v1**
- Bundled contract at 15-20% discount (no commercial mechanism without this)
- SSO / shared login (minimum credibility for any "unified platform" claim)
- Flag state as a filterable Pendo segment within 5 minutes (demonstrates the thesis directionally)
- Combined audit log export (unlocks regulated-vertical accounts; HealthTech and FinServ segment)

**Cut from v1**
- Real-time cohort generation (<30 second latency)
- Unified experimentation governance layer
- MCP/agent APIs
- New logo engineering-led sales motion; v1 is overlap-account retention and expansion only

**Gray Zone**
- Engineering sales ICs: hire pre-close or post-close? Pre-close signals conviction; post-close risks 6-month delay. Recommendation: hire 2 engineering-focused SEs at close, validate before full team build.
- Unified product navigation: SSO-only feels like a shortcut to buyers. A lightweight "launch from Pendo" deep link to the LaunchDarkly flag UI within the Pendo sidebar is a credible v1 compromise worth the incremental effort.

**Gap Analysis Table**

| Press Release Claim | Current Reality | Severity | Action |
|---|---|---|---|
| Real-time flag-state behavioral cohorts | Separate data models; no shared identity; export-only sync | Critical | Build (12-18 months post-close) |
| Unified product experience, single UI | Two separate UIs; no shared nav or session | Critical | Build phased: SSO first, then unified nav |
| Engineering-led sales motion | PM-oriented GTM only; no CTO/DevOps playbook | Critical | Hire + build (12 months) |
| Bundled pricing; single contract | Two separate contracts and billing systems | Major | Operational (2-3 months post-close) |
| Unified experimentation governance | Two separate experiment runtimes; no combined layer | Major | Build (6-12 months) |

**Sources**
- IDEO Desirability/Feasibility/Viability framework: https://designthinking.ideo.com - applied to gap severity and effort classification
- Prior module outputs: Future Press Release, Discovery and Validation Plan, Competitive Landscape, Elevator Pitches, ICP - figures and strategic judgments carried forward verbatim
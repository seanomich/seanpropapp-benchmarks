**Selected personas for JTBD deep dive** (B2B rule: 2 Buying Office, 2 User, 1 any)

- **VP Product / CPO** (Buying Office) — core Pendo wallet, largest budget pool (product analytics $8–10B), sponsor of the unified loop.
- **VP Eng / Platform** (Buying Office) — owns the LaunchDarkly budget and is the gatekeeper to the release-control wallet the thesis depends on.
- **Developer / Integration Eng** (User) — integration quality determines whether the "loop" is one product or two products billed together.
- **Product Ops / Data Lead** (User) — daily operator who must turn flag + adoption data into a single answer for leadership.
- **Growth / Experimentation PM** (User, +1) — sits at the Statsig collision point, the most intense competitive pain in the thesis.

**JTBD Analysis Table**

| Persona | Primary JTBD ("When I... I want to... so I can...") | Emotional / Social JTBD | Current Workaround | Switching Trigger |
|---|---|---|---|---|
| VP Product / CPO | When I ship a feature, I want to see within hours whether it moved the metric and adoption, so I can scale, fix, or kill it without waiting on engineering. | Kill the "shipping blind" fear; be seen as a data-driven leader, not a guesser. | Pendo analytics + separate flag tool + manual eng pulls, stitched in slides. | Renewal stack-up (Statsig/Amplitude/LD) or a release that analytics flagged too late. |
| VP Eng / Platform | When I roll out risky code, I want progressive delivery with instant rollback, so I can protect uptime and avoid 2am incidents. | Remove blast-radius anxiety; be seen as guardian of reliability, not the bottleneck. | LaunchDarkly standalone; resists bundling PM tooling into the eng stack. | CFO/procurement consolidation mandate, but only if release control is not degraded by the merge. |
| Developer / Integration Eng | When I instrument a feature, I want one SDK and event model feeding flags and analytics, so I can avoid double-tagging and reconciling two schemas. | Escape integration-debt dread; look competent, not the owner of brittle glue. | Custom middleware piping LD events into Pendo/warehouse; dbt models. | A genuinely unified SDK/API; absent that, keeps DIY glue and treats the deal as two bills. |
| Product Ops / Data Lead | When leadership asks "did the release work?", I want one source of truth linking flag exposure to adoption, so I can answer without manual joins. | End reconciliation fatigue; be the trusted truth-teller. | Snowflake joins + BI dashboards stitching exposure and usage. | Pre-joined exposure-to-adoption data delivered out of the box. |
| Growth / Experimentation PM | When I run an experiment, I want flags, targeting, and stat-sig analysis in one flow, so I can iterate weekly without a data scientist. | Avoid shipping false wins; be seen as a rigorous growth driver. | Statsig (free/low tier) or Optimizely; homegrown stats on the warehouse. | Parity with Statsig's unified flow at comparable price; otherwise Statsig's cheap entry holds. |

**Critical Assessment**

The deal's two best-funded jobs (the CPO measuring outcomes, the VP Eng shipping safely) are real but already "good enough" via best-of-breed point tools, so neither budget-holder feels an unmet primary job acute enough to force a switch on its own. The genuinely unmet job is the integration job, pre-joined exposure-to-adoption truth, owned by the Developer and Data Lead, but those personas hold little signing authority, so the value accrues exactly where the budget does not. This is the binding risk: the acquisition solves a secondary consolidation/integration job rather than an unmet primary one, and unless unification produces a new must-have outcome (a question no single tool can answer today), it is bundling two satisfied wallets. Meanwhile Statsig already delivers the experimentation PM's unified flow at lower cost, compressing the differentiation window before the integrated loop ships. Verdict: defensibility improves only if the merged SDK creates a closed "ship to measure" loop that point tools structurally cannot replicate; if integration is shallow, the personas keep their workarounds and the thesis collapses into cross-sell, not a moat.

**Sources**
- [Jobs To Be Done](https://hbr.org/2016/09/know-your-customers-jobs-to-be-done) - JTBD framing (Christensen) for functional plus emotional/social jobs.
- [Build vs Buy](https://www.linkedin.com/pulse/build-vs-buy-make-beer-taste-better-sean-o-neill/) - DIY-glue persistence as the integration-job switching barrier.
- [When Code Gets Cheap, What Comes After SaaS?](https://www.linkedin.com/pulse/when-code-gets-cheap-what-comes-after-sean-o-neill-kfsve/) - moat-via-integration vs. bundling distinction.
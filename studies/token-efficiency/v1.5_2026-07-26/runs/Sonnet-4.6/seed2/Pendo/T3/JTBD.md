**Selected Personas for JTBD Deep Dive**

Five personas selected from the ICP module, applying B2B rules (2 Buying Office minimum, 2 User minimum, 1 any category):

1. **VP Engineering / CTO** (Buying Office) - controls the largest LaunchDarkly-side budget; delivery risk and R&D velocity are directly board-visible concerns
2. **CPO / VP Product** (Buying Office) - controls the Pendo-side budget; the cross-sell anchor and the commercially highest-value persona for the combined entity
3. **Product Manager / Growth PM** (Key User) - highest daily-use differentiation of the combined platform; strongest stickiness driver post-adoption
4. **Platform / DevOps Engineer** (Key User) - owns flag lifecycle and SDK governance; a technical adoption gate whose resistance kills deals post-sale
5. **Developer / Integration Engineer** (Agentic/Integration) - programmatic API access and AI workflow embedding; covers agentic surface requirement and the highest-growth emerging use case

**JTBD Analysis Table**

| Persona | Primary JTBD ("When I... I want to... so I can...") | Emotional/Social JTBD | Current Workaround | Switching Trigger |
|---|---|---|---|---|
| VP Engineering / CTO | When I accelerate releases, I want one control plane for flag rollout and outcome measurement, so I can demonstrate R&D velocity without trading stability. | Fear of an incident traced to an uncontrolled flag; wants to be seen as the delivery modernizer, not the engineer who broke production. | LaunchDarkly for flags; Datadog for incident detection; Pendo or Amplitude for analytics; no unified view across all three. | A post-rollout incident that analytics could not explain quickly, or a board demand for measurable R&D ROI. |
| CPO / VP Product | When I ship a feature, I want behavioral adoption data tied to the rollout cohort, so I can ramp or roll back within hours, not weeks. | Anxiety about shipping features that get ignored; wants to be seen as outcome-driven, not output-driven. | Manual SQL join of LaunchDarkly flag data and Pendo event data; async analysis cycle that delays decisions by days. | A competitor team ships and measures a feature in the same sprint; executive asked why it takes 3x longer to reach an insight. |
| Product Manager / Growth PM | When I roll out a feature to a new segment, I want to target by behavioral cohort, so I can run a clean experiment and ship with confidence. | Frustrated at being data-rich but insight-poor; wants to be seen as rigorous and experimental, not shipping by intuition. | Manual sync of Pendo segments into LaunchDarkly via CSV export or custom API script; targeting logic duplicated in two tools. | A failed rollout traceable to misaligned segment targeting that unified context would have prevented. |
| Platform / DevOps Engineer | When I audit the flag inventory before a release, I want automated lifecycle management and stale-flag detection, so I can prevent flag debt from becoming a production risk. | Quiet anxiety about technical debt no one sees until an outage; wants to be known as the disciplined engineer, not just the fast one. | Manual flag audits in spreadsheets; periodic cleanup sprints; ad-hoc Slack channels to coordinate flag retirement. | A production incident traced to an orphaned flag, or a VP Eng mandate to instrument delivery quality metrics. |
| Developer / Integration Engineer | When I build an internal tool, I want a single API for flag state and usage analytics, so I can embed delivery intelligence into CI/CD pipelines without manual handoffs. | Frustrated by SDK fragmentation and brittle cross-tool integrations; wants to build reliable, low-maintenance systems that colleagues trust. | Custom scripts stitching the LaunchDarkly REST API with the Pendo REST API; integrations break on SDK version updates. | A native unified API exposing both flag state and analytics in one call, or a first-party CI/CD plugin. |

**Agentic/Integration Note:** The combined platform must expose a unified REST or GraphQL API surface that returns flag state and correlated usage events in a single call. Without this, the Developer persona maintains two brittle integrations, negating a core combined-entity value claim. As AI product teams embed flags into LLM prompt-variant pipelines on a 12-month horizon, the API surface shifts from a developer convenience to a retention-critical requirement.

**Critical Assessment**

The JTBD analysis reveals that the deepest pain points are data-bridging problems, not missing point-tool capabilities. LaunchDarkly and Pendo each already solve their respective functional jobs; the unmet job is connecting flag targeting context to behavioral measurement within a single workflow - and that is a real, underserved need. However, the acquisition only delivers on this job if the combined entity builds a genuine shared data layer; a GTM bundle without integrated segment and event context solves IT Procurement's consolidation job while leaving the CPO's and Product Manager's primary jobs completely unmet. The critical assumption embedded in the SOM projection is that deep product integration is achievable within 12-24 months: if integration remains UI-level only, Amplitude-plus-Split.io and Optimizely's stack retain a credible counter-narrative, and the premium valuation implied by a combined $5B-plus enterprise value is very difficult to justify.

---

**Sources**

Jobs To Be Done framework:
- [Jobs To Be Done - HBR](https://hbr.org/2016/09/know-your-customers-jobs-to-be-done) - Christensen JTBD framework applied to persona switching trigger and outcome framing

Practitioner pain evidence:
- [G2 Feature Management reviews](https://www.g2.com/categories/feature-management) - flag lifecycle and debt management pain (practitioner-sourced, behavioral evidence)
- [G2 Product Analytics reviews](https://www.g2.com/categories/product-analytics) - analytics-to-flag workflow gap evidence

API and integration surface:
- [LaunchDarkly REST API documentation](https://apidocs.launchdarkly.com) - API surface assessment for Developer/Integration Engineer JTBD
- [Pendo Developer documentation](https://developer.pendo.io) - event model and REST API reference

Methodology:
- [Hidden Revenue Leaks: Test Your Assumptions](https://www.linkedin.com/pulse/hidden-revenue-leaks-test-your-assumptions-sean-o-neill/) - assumption testing applied to switching trigger and JTBD validation
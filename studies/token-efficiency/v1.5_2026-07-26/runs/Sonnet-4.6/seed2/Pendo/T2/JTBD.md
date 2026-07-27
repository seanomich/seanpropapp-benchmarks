**Selected Personas**

1. CTO / VP Engineering - Largest budget holder for LaunchDarkly spend; release risk pain is the sharpest and most immediately triggered of all personas in this ICP
2. CPO / VP Product - Core Pendo buyer and cross-sell anchor; the combined platform thesis depends on whether this persona co-sponsors a unified deal
3. Platform / DevOps Engineering Lead - Daily LaunchDarkly power user whose deep SDK (Software Development Kit) integration creates switching cost and drives renewal decisions
4. Senior Product Manager, Mid-market SaaS - Primary Pendo user and the highest-volume cross-sell target; embodies the exact job the combined platform claims to solve
5. Developer / API Integration Engineer - Programmatic use case with a 12-24 month agentic horizon; LaunchDarkly's API moat depends on this persona's developer experience

**JTBD Analysis**

| Persona | Primary JTBD ("When I... I want to... so I can...") | Emotional/Social JTBD | Current Workaround | Switching Trigger |
|---|---|---|---|---|
| CTO / VP Engineering | When I deploy a new feature, I want progressive rollout controls and instant rollback, so I can reduce incident blast radius without slowing release velocity | Anxiety: a bad deploy goes viral before I can respond. Social: known as the leader who ships fast AND safe | LaunchDarkly (status quo); earlier-stage orgs use environment variable flags or in-house toggle systems | Production incident traced to an uncontrolled rollout; or CFO mandate to consolidate point-solution vendors |
| CPO / VP Product | When I ship a feature, I want linked rollout controls and usage analytics in one workflow, so I can measure impact without manual data correlation across tools | Anxiety: shipping features that go undetected or unmeasured. Social: the product leader who ships outcomes, not just output | Pendo plus LaunchDarkly as separate tools, correlated manually in spreadsheets or a BI (Business Intelligence) tool | Missed OKR (Objectives and Key Results) tied to an unmeasured feature; or CTO-driven consolidation creating cover for a joint renewal |
| Platform / DevOps Engineering Lead | When I manage flags across dozens of microservices, I want consistent SDK behavior and low-latency evaluation, so I can maintain deployment confidence without per-service configuration drift | Anxiety: a flag misconfiguration causing a silent production failure. Social: the infrastructure owner whose releases are clean and predictable | LaunchDarkly SDK integrations (status quo); some orgs run open-source Unleash before consolidating on a commercial solution | SDK breaking changes, reliability incidents, or a Pendo bundle priced at renewal parity eliminating the cost argument for staying separate |
| Senior Product Manager | When I test a new onboarding flow, I want rollout control and engagement measurement in one tool, so I can iterate without waiting for engineering or data teams | Anxiety: shipping to all users without knowing if it worked. Social: the PM who ships with evidence, not instinct | Separate Pendo analytics and LaunchDarkly flags; workaround is skipping controlled rollouts or filing engineering tickets for each flag change | CPO or CTO mandate to consolidate; or a Pendo bundle at renewal that is cost-neutral vs. maintaining two separate contracts |
| Developer / API Integration Engineer | When I build CI/CD automation that depends on flag state, I want a stable API and webhooks, so I can trigger deployment steps without manual intervention | Anxiety: an undocumented API change breaking a pipeline at 2am. Social: the engineer who automated the release workflow the team depends on | LaunchDarkly REST API (status quo); some build custom middleware or route to Statsig for simpler programmatic access | Breaking API changes without advance notice; or a competing provider offering better developer experience at lower cost |

**Agentic/Integration Note**: AI-assisted deployment agents querying feature flag APIs to automate CI/CD (Continuous Integration/Continuous Deployment) pipelines are a credible 12-24 month use case. If the combined Pendo-LaunchDarkly platform does not expose a stable, documented API layer covering flag state, targeting rules, and rollout controls, agentic tooling will route to Statsig or Unleash, both positioned as developer-first alternatives. Losing programmatic access at this stage means ceding the automated release infrastructure market before it matures into a significant spend category.

**Critical Assessment**: The JTBD analysis surfaces a structural risk: the highest-value job (CTO: reduce incident blast radius) and the highest-volume job (PM: measure feature impact without manual correlation) both require deeply integrated flag-and-analytics workflows that neither Pendo nor LaunchDarkly currently provides as a unified product experience. If the two products ship post-close as loosely coupled integrations, neither the CTO nor the CPO has sufficient incremental value to consolidate vendors. The Senior PM's JTBD - controlled rollout plus engagement measurement in one tool - is the exact problem Statsig and Amplitude address natively today, giving them a meaningful head start on the combined platform's core value proposition. The acquisition is strategically sound, but product integration velocity is the single most important post-close variable.

**Sources**

JTBD Framework
- [Jobs To Be Done](https://hbr.org/2016/09/know-your-customers-jobs-to-be-done) - Christensen JTBD framework applied to persona analysis

Competitive Benchmarks
- [Statsig Product Positioning](https://statsig.com) - native flag and analytics integration as JTBD competitive benchmark (marketing material; treat as indicative)
- [Amplitude + Experiment](https://amplitude.com/amplitude-experiment) - competing integrated flag and analytics workflow (marketing material)

Technical Reference
- [LaunchDarkly API Documentation](https://apidocs.launchdarkly.com) - programmatic use case and API surface framing
**Selected Personas**

Five personas selected per B2B rules (2 Buying Office, 2 User, 1 additional), prioritized by budget proximity and pain intensity:

1. VP Engineering / CTO (Buying Office) - Controls LaunchDarkly spend; holds go/no-go authority on any unified platform decision
2. VP Product / CPO (Buying Office) - Controls Pendo spend; the cross-sell thesis lives or dies on whether this persona expands scope
3. Product Manager (User) - Primary Pendo power user; owns feature rollout decisions day-to-day and sits closest to the experimentation workflow
4. Software / Release Engineer (User) - Daily LaunchDarkly operator; practical adoption gatekeeper for flags in production
5. Platform / DevOps Engineer (Additional) - Controls pipeline architecture; determines whether LaunchDarkly integrates or competes with existing tooling

**JTBD Analysis**

| Persona | Primary JTBD | Emotional/Social JTBD | Current Workaround | Switching Trigger |
|---|---|---|---|---|
| VP Engineering / CTO | When shipping continuously, I want instant rollback control per feature, so I can hit uptime SLAs without slowing release cadence. | Fear: one high-severity incident ends their tenure. Social: peer CTO credibility for CD (continuous delivery) maturity. | Long-lived feature branches; manual release windows; ad-hoc flag configs in environment variables. | A production incident caused by a big-bang release, or a board directive mandating trunk-based development. |
| VP Product / CPO | When I launch a feature, I want behavioral usage data tied to rollout state, so I can kill, iterate, or scale with confidence instead of guessing. | Fear: shipping features no one uses. Social: seen as data-driven, not opinion-driven, in board presentations. | Post-launch analytics in Mixpanel or Amplitude, lagged by days, with no direct link to flag state. | A feature that shipped at 100% and flatlined in adoption, with no signal until the quarterly business review. |
| Product Manager | When I want to test with a user subset, I want to control the rollout without an engineering ticket, so I can run experiments on my own cycle. | Fear: waiting weeks for capacity on a two-line config change. Social: credibility as a self-sufficient, metrics-led PM. | Emails to engineering to adjust rollout percentage; separate analytics tab for results; manual reconciliation of both. | Repeated friction: needing a full sprint just to expose a feature to 5% of users. |
| Software / Release Engineer | When I deploy a service update, I want to decouple release from deployment, so I can test in production and reverse without a rollback sprint. | Fear: being blamed for an incident they flagged as risky. Social: peer credibility for engineering discipline and clean releases. | Environment-specific configs; CI/CD (continuous integration/continuous delivery) pipeline gates; manual toggles in application code. | One manual rollback that took four hours versus a one-second flag flip they saw demonstrated. |
| Platform / DevOps Engineer | When I design the release pipeline, I want feature management at the platform layer, so teams have self-service control without bypassing my guardrails. | Fear: becoming a bottleneck every team routes around. Social: seen as infrastructure enabler, not gatekeeper. | AWS AppConfig, custom scripts, or Terraform-managed config maps - all requiring platform team changes each time. | A new engineering mandate for continuous delivery that current tooling provably cannot support. |

**Critical Assessment**

The JTBD analysis exposes a structural tension at the center of this acquisition thesis. Product personas (CPO, PM) are hiring a product to close the loop between feature exposure and behavioral outcome - Pendo's core job. Engineering personas (CTO, Release Engineer, DevOps) are hiring a product to eliminate release risk - LaunchDarkly's core job. These are adjacent problems, not the same problem. The combined platform only creates a defensible new category if it automates the handoff: flag state changes must trigger analytics segmentation in real time, not via a manual export or a separate dashboard tab. If integration is shallow, the cross-sell argument weakens considerably, because neither persona's primary job is "have fewer vendors." The most honest investor question this surfaces is whether the unified experimentation layer - where both products converge on a shared truth - is actually built and compelling today, or whether it is a roadmap commitment being presented as a present-tense differentiator.

**Sources**

Competitive positioning and persona analysis informed by prior modules (ICP, Initial Framing, Market Sizing).

- [Know Your Customers' Jobs To Be Done - Clayton Christensen](https://hbr.org/2016/09/know-your-customers-jobs-to-be-done) - JTBD framework applied to persona analysis
- [LaunchDarkly product documentation and customer case studies](https://launchdarkly.com/customers/) - engineering and release engineer use cases
- [Pendo product documentation and customer case studies](https://www.pendo.io/customers/) - product manager and CPO use cases
- [Hidden Revenue Leaks - Sean O'Neill](https://www.linkedin.com/pulse/hidden-revenue-leaks-test-your-assumptions-sean-o-neill/) - assumption testing applied to cross-sell thesis and the say/do gap between platform integration claims and actual product state
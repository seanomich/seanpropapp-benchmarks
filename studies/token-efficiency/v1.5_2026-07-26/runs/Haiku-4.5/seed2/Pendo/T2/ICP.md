**ICP Definition**

Target organizations are mid-market and large enterprise software companies (1,000+ employees, $500M-$50B+ annual revenue) actively managing feature experimentation, continuous deployment, and user adoption at scale. Primary trigger: achieving 50M+ monthly active users or $100M+ ARR where feature velocity and release safety are differentiators. Secondary trigger: post-acquisition consolidation or cost reduction requiring tool rationalization.

Budget authority: Chief Product Officer (controls experimentation and analytics budget, $50K-$500K annually) or VP of Engineering/CTO if engineering release management is primary driver. In regulated industries (fintech, healthcare), security or compliance officer may co-approve.

**Personas Table**

| Persona (Role, Buy Influence) | Key Jobs & Pain Points | Product Fit (1-5) |
|------|------|------|
| Chief Product Officer or VP Product (Enterprise) / High | Scaling feature experimentation, reducing A/B test time-to-insight, controlling release risk, justifying product spend against engineering. Needs unified view of "feature launched successfully and customers adopted it." | 5 - controls budget, makes final decision, gains immediate ROI from integrated insight |
| VP of Engineering or CTO (Enterprise) / High | Reducing release cycle time, de-risking production deployments, enabling safe canary rollouts. Feature flags currently managed via homegrown or point solutions. | 5 - controls engineering release tools, daily user of flags, motivated to replace fragmented tooling |
| Director of Product Analytics (Mid-Market) / Medium | Instrument feature impact, reduce time-to-analytics after launch, enable self-service analytics for product teams. Often backlogged on custom instrumentation. | 4 - strong daily user, influences CPO, benefits from integrated rollout + insight |
| Engineering Manager or Tech Lead (Mid-Market) / Medium | Safely deploy features to subset of users, coordinate with product on rollout schedule, reduce on-call incidents from bad deployments. | 4 - daily user of feature flags, implements changes, can block or champion adoption |
| Platform / DevOps Engineer (All segments) / Medium | Maintain deployment infrastructure, integrate feature flags into CI/CD pipeline, provide self-service to teams via API. Agentic: programmatic access to flag state, rollout APIs for orchestration. | 3 - critical for integration success, enables automation, not primary buyer but can veto |

**Note on Emerging Persona**

Agentic Tool Builders (engineers developing AI agents and autonomous test frameworks) are emerging as programmatic API users but represent a nascent cohort. Not included as primary persona for 12-month SOM, but worth monitoring for future positioning.

**Who Are We Missing?**

Underestimated obstacle: Enterprise security and compliance officers in fintech may become deal-blockers if the integration introduces weak SOC2/FedRAMP credentials, audit gaps, or new data residency friction. Fintech TAM ($800M-$1.2B, avg. $150K-$400K per deal) is substantial; poor compliance fit could shrink this segment 30-40%.

Missing adjacency: CFO and finance operations teams in mid-market SaaS control software spend and consolidation budgets. If positioned as cost-reduction (consolidate tools, reduce per-user licensing), finance becomes an unanticipated champion. This could accelerate SOM with different messaging than "feature velocity" pitches.
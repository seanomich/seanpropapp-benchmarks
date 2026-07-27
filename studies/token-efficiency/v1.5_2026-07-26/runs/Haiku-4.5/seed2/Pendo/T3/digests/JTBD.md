# JTBD DIGEST — PERSONAS & STRATEGIC DECISIONS

**5 Personas**
1. VP Product (Enterprise, core buyer, largest budget) — velocity
2. VP Engineering (Enterprise, co-core, equal budget influence, daily user) — safety  
3. Senior PM (Mid-market, high-influence, volume driver) — experimentation
4. Platform/Integration Engineer (stickiness anchor) — integration
5. Engineering Manager (Mid-market, operational user) — standardization

**Load-Bearing JTBD Demands**
- **VP Product**: real-time impact on user adoption & business metrics; *single platform: flags + analytics + rollout controls*
- **VP Engineering**: progressive rollouts + instant kill switches + full visibility; *centralized management + instant rollback + audit trails*
- **Senior PM**: A/B tests + engagement metrics + user feedback together in roadmap context; *unified: flags + A/B testing + in-app analytics + feedback*
- **Platform Eng**: clean APIs consumed without custom wrappers; *native SDKs, first-class CI/CD integration, long-term API stability*
- **Eng Manager**: visibility into deployed flags + standardized release processes; *centralized management + audit trails + team-level controls*

**Critical Assessment — Mismatch & Risk**
- LaunchDarkly alone addresses: velocity, safety, standardization
- **Mismatch**: Senior PM JTBD (cohort adoption + engagement) unsolvable by LaunchDarkly without Pendo in-app analytics
- VP Product/Engineering: **replacement buys, not expansion**
- **Platform Eng stickiness depends ENTIRELY on API robustness, not bundling**
- IF cross-sell positioning: two separate tools vs. best-of-breed alternatives
- **Investor thesis**: Does bundling reduce friction vs. composable solutions, or enable competitors to erode via superior APIs?
- **Integration risk**: Without frictionless APIs, Platform Eng builds custom bridges or defects

**Stickiness lever**: Reduce integration friction, not add lock-in
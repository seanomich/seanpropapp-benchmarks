# DIGEST: JTBD Analysis

**PERSONAS & FIT SCORES** (1–5 scale)
- VP Engineering [Enterprise]: Fit 5 | 500+ engineers, weekly releases
- CTO [Regulated: FI/HC]: Fit 5 | Audit + compliance accountability
- VP Product [Enterprise]: Fit 4 | Feature velocity + customer segment visibility
- Engineering Manager [SaaS 100–1k]: Fit 4 | Flag sprawl + team capacity bottleneck
- DevOps/Release Manager: Fit 3 | Release + incident orchestration

**PRIMARY JTBDs**
- VP Eng: Control feature availability without halting pipeline → maintain velocity + reduce incident risk
- CTO: Immutable, timestamped audit trails with documented approval → regulatory proof
- VP Product: Real-time segment-level adoption/engagement/conversion tied to flags → rollout decisions without analytics lag
- Eng Manager: Automated targeting + A/B testing infrastructure → unblock engineers from flag/QA overhead
- DevOps: Unified flag/environment/rollback interface → reduce rollback time + coordination overhead

**SWITCHING TRIGGERS**
- VP Eng: major incident traced to deployment + board pressure on incidents; OR talent loss to faster companies
- CTO: failed audit OR new regulatory change-control mandate
- VP Product: customer damage from launch OR lost competitive visibility OR board pressure on feedback-loop speed
- Eng Manager: infrastructure overhead consuming 3rd hire; OR talent loss; OR velocity pressure
- DevOps: major incident from slow rollback OR pressure on cycle-time/canary deployment support

**CRITICAL ASSESSMENT—DECISIONS**
- Acquisition solves right problems for 3/5 personas (VP Eng, Eng Manager, VP Product); caveat below
- **KEY**: VP Product JTBD (segment-level impact metrics) NOT solved by LaunchDarkly alone → requires Pendo analytics↔flag integration as strategic differentiator
- **STRATEGIC RISK**: If separate post-acquisition, bundling thesis collapses; customers revert to Pendo + Split.io/Optimizely
- Gaps: CTO needs audit integration (Pendo logging↔LD controls); DevOps needs flag-driven incident orchestration + canary support (LD roadmap unclear)
- **REQUIRED 6-month priorities**: (1) Pendo analytics-to-flags workflow; (2) audit-trail integration
- **If deprioritized**: LD becomes commodity software; no moat/cross-sell velocity gain
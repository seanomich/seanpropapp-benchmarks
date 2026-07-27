**JTBD MODULE DIGEST**

**Selected Personas (5)**
- VP Eng / Head of Platform — Buying Office; primary LaunchDarkly budget holder
- CPO / VP Product — Buying Office; primary Pendo budget holder
- Platform / DevOps Engineer — User; LaunchDarkly technical champion
- Product Manager — User; Pendo champion; flag budget: none
- Engineering Mgr / Release Lead — Influencer; cross-product coordinator

**Primary JTBDs**
- VP Eng: controlled progressive rollout + instant kill-switch → velocity without uptime SLA trade-off
- CPO: behavioral adoption data tied to release cohort → evidence-based roadmap defense
- Platform Eng: flag governance + automated stale-flag cleanup → prevent sprawl-caused reliability incidents
- PM: self-serve behavioral adoption data → iterate next sprint, not in 3 weeks
- Eng Mgr: single view of active flags + early behavioral signals → rollback without war room

**Switching Triggers (verbatim)**
- VP Eng: prod incident from uncontrolled rollout; SOC 2 audit flagging missing flag audit trail
- CPO: board pressure for feature ROI; failed feature consuming 6 months eng with zero adoption data
- Platform Eng: security audit flagging unowned flags; prod incident from stale flag
- PM: losing roadmap debate for lack of behavioral evidence
- Eng Mgr: botched rollout triggering executive escalation; peer org shipping 2× faster

**Explicit Decisions / Strategic Judgments**
- **Strongest JTBD match:** CPO + PM closed loop (targeted release → behavioral measurement)
- **Weakest link:** VP Eng's primary job (release safety, governance, uptime) already adequately served by LaunchDarkly standalone; acquisition does not obviously improve it
- **Sharpest risk:** Buyer misalignment — PM feels post-release analytics pain acutely but does not control flag budget; VP Eng controls flag budget but does not feel analytics pain urgently
- **First hypothesis to test:** Cross-sell buyer alignment must be validated against actual customer conversations before any deal closes
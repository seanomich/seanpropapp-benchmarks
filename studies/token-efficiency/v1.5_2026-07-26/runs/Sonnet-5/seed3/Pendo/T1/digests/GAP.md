**DIGEST — Gap Analysis**

**Framing:** Future Press Release (2028 end-state: unified schema, same-day revenue attribution, 4-6 week opt-in activation) vs. current 2026 reality: Pendo=adoption analytics no flagging; LaunchDarkly=flagging, no adoption/revenue tie; products not technically integrated. IDEO lens: Desirable (confirmed CPO/PM/Analyst, per JTBD/Customer Quotes modules); Feasible only for "basic joined report," not full schema; Viability unproven — no contract has tested willingness to pay (Discovery & Validation module). **Critical path = minimal cross-product reporting view, not full revenue attribution/AI recs.**

**MSP — IN:** read-only dashboard joining LaunchDarkly flag-rollout events + Pendo adoption metrics (feature usage, guide completion) via shared account/feature key; daily batch refresh; paid add-on, existing dual customers only; scoped to PM/Growth-Data Analyst; "early access" framing, limited SLA.
**MSP — OUT:** same-day revenue attribution, AI keep/iterate/kill recs, unified schema, shared SSO/access control, LaunchDarkly SDK/deploy changes.

**Effort/Risk (Effort: M/L/XL/S):**
- Basic cross-product join — M — risk: inconsistent account/feature-key mapping → silent data errors; without it, no MSP.
- Revenue attribution engine — XL — risk: net-new billing/usage pipeline, wrong attribution worse than none; deferred to v2/v3, launch on adoption-lift instead.
- Unified single schema — XL — risk: multi-quarter rearchitecture vs. 12-18mo competitive window (Competitive Landscape module); sell v1 as "connected" not "unified."
- Shared access-control/SOC 2 — L — risk: security review delays enterprise deals; launch mid-market only if unresolved.
- Dedicated onboarding specialist — S — low risk; self-serve substitutes if cut.

**Non-negotiable:** basic combined view; "early access add-on" framing; CPO/PM/Analyst-first scoping (Early Adopter track).
**Cut from v1:** revenue attribution, AI recs, full schema unification, shared access control/SSO, dedicated onboarding.
**Gray zone:** expose LaunchDarkly data to engineering users in v1, or stay PM-only until "two no's, not one yes" risk tested with CTO interviews.

**Table severities:** Unified schema=Critical/Build; Revenue attribution=Critical/Build; 4-6wk activation=Major/Build; Shared SOC2/access=Major/Build; Onboarding specialist=Minor/Build-Partner; Unchanged SDKs=Minor/N/A.
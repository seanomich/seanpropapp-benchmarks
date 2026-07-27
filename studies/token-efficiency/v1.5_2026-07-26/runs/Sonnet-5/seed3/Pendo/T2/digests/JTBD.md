**MODULE: Jobs To Be Done — DIGEST**

**Persona selection (B2B rule: 2+ Buying Office, 2+ User, 1 other):**
1. CPO/VP Product (Buying Office) — holds active Pendo budget, nearest renewal trigger, largest immediate budget pool.
2. VP Engineering/CTO (Buying Office) — holds LaunchDarkly budget, highest-risk stakeholder; deal economics hinge on this persona's buy-in vs. resistance.
3. Product Manager (User) — targeted by "did this feature work" gap.
4. Release/DevOps Engineering Lead (User) — daily LaunchDarkly operator; determines retention of existing base.
5. Platform Engineer/API Integrator (remaining slot) — governs integration depth/API stability, tests the "unified platform" claim.

**JTBD table (functional job → key workaround → switching trigger):**
- CPO/VP Product: unify release-to-adoption reporting for renewal justification → manual spreadsheet cross-referencing → visible contract-level integration.
- VP Eng/CTO: protect release velocity from PM-tool interference → standalone LD, evaluates Statsig/Split → proof integration doesn't touch flag-evaluation path, or CFO consolidation pressure.
- PM: auto-correlate flag rollout with adoption data → manual export/join → low-effort native integration.
- Release/DevOps Lead: fast, reliable targeting/kill-switch → runs LD standalone, resists Pendo UI changes → zero added latency/complexity, likely needs Pendo opt-out.
- Platform Engineer: stable documented APIs, no lock-in → uses LD SDKs directly → 12+ months demonstrated API/SDK continuity.

**Agentic/Integration note:** API/SDK parity (not UI) is the Platform Engineer's trust signal; degraded APIs → migration to Statsig/Unleash/Flagsmith, pulling VP Eng support. Programmatic access = retention requirement now, not roadmap item, given 12-24mo agentic flag-orchestration horizon.

**Critical Assessment (structural mismatch):** Deal serves CPO/PM (ICP fit 5) but not VP Eng/CTO or DevOps Lead (ICP fit 2-3), who hold LD's actual budget/daily use and whose job is protection from PM overhead, not adoption analytics. Risk: wins low-urgency PM persona, alienates renewal-controlling engineering persona; LaunchDarkly's existing ARR base (the SOM asset) is at stake before Pendo cross-sell upside materializes. Platform Engineer API continuity = swing factor.

**Sources:** Christensen JTBD framework (HBR); prior ICP/Initial Framing modules (fit scores, budget-holder analysis, Statsig/Split competitive context).
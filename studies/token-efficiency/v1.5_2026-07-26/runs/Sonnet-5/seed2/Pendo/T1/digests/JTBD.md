**DIGEST — Module: Jobs To Be Done**

**Selected Personas (5, all named):**
- VP Engineering/CTO (Buying Office) — largest budget, integration-risk veto.
- VP Product/CPO (Buying Office) — primary existing Pendo buyer; core value claim owner.
- Compliance/Risk Officer (Buying Office) — gatekeeper for FedRAMP-regulated segment; slow cycle, highest deal value.
- Platform/DevOps Lead (User) — day-to-day LaunchDarkly operator; migration-disruption exposure; source of bottom-up resistance (per ICP module).
- Product Manager (User) — merged rollout-to-adoption beneficiary; most acute fragmentation pain.

**JTBD table (persona → primary job → workaround → trigger), verbatim key points:**
- CTO: cut vendor sprawl/integration risk → separate LD/analytics contracts reconciled at renewal → trigger: CFO-mandated consolidation review or overlapping renewals.
- CPO: unify rollout+usage view for PLG proof → manual Pendo/LD spreadsheet stitching → trigger: high-visibility failed launch traced to missing flag-to-adoption visibility.
- Compliance: documented release governance for audits → manual trails/unintegrated LD approval logs → trigger: failed/near-failed audit re release controls.
- DevOps Lead: frictionless flag/rollback tooling → LD used standalone, disconnected from stack → trigger: only integration that measurably cuts overhead; otherwise resists.
- PM: adoption data tied to flag state → manual, lagging cross-referencing → trigger: unified view with minimal workflow overhead.

**Critical Assessment — key judgment (load-bearing):**
Deal thesis best fits PM/CPO fragmentation pain (validated). DevOps Lead's JTBD (reliability, low friction) is a switching **deterrent**, not trigger — echoes ICP-flagged developer-resistance risk. Verdict: solves buying-office problem (consolidation/governance/cost) better than frontline-user problem → churn/adoption risk if integration adds friction. CTO/Compliance jobs are real but secondary (cost/risk-avoidance); buying-office wins won't offset seat/usage erosion if DevOps/PM users disengage. Success gated on integration design addressing DevOps JTBD, not just sales narrative.
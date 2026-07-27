**DIGEST — Gap Analysis**

**Vision vs reality**
- Vision: unified, governed, versioned, callable API spanning release control (LaunchDarkly) + product data (Pendo), auto-rollback wired to adoption/revenue.
- Reality: two products, two buyers, two data models; no shared identity/audit; Pendo consumed via dashboards, not programmatically.
- Gap = integration + GTM, not invention. Critical path: merged governed API + proof flag-level events join to Pendo adoption/revenue on one workflow (single dependency the synergy thesis rests on).

**MSP** — productized integration joining LaunchDarkly flag state to Pendo adoption/revenue for a defined release; one authenticated versioned API + one closed-loop view, unified SSO, RBAC, shared audit log.
- IN: cross-estate identity/access/audit; flag-to-outcome attribution on single workflow; callable read API over joined data; manual/semi-auto rollback on outcome threshold.
- OUT: autonomous self-rollback; agent auto-optimization; deep bidirectional write APIs; Statsig experimentation parity.
- Buyer: Platform Eng or joint VP Eng/VP Product. Not yet agentic control plane.

**Effort/Risk (critical gaps)**
- Merged governed API — L; data-model + audit scope balloon; blocks v1 (this is the product).
- Flag-to-outcome attribution — M; noisy/disputable; blocks v1 (differentiated promise).
- Automated self-rollback — L; false-positives erode trust; v1 OK with assisted, full = v2.
- Agent-ready endpoints/substrate — XL ongoing; Statsig-in-OpenAI risk; v1 deferrable but roadmap-required (underwrites exit multiple).
- Converged-buyer GTM — M (org); siloed budgets; v1 launches via Platform Eng wedge but platform pricing won't hold.

**Non-negotiable v1**: unified SSO/access/audit; attribution on ≥1 workflow; one versioned callable read API; assisted rollback.

**Cut to v2/v3**: autonomous self-rollback; agent auto-optimization; Statsig experimentation parity; deep bidirectional write APIs; broad certification.

**Gray zone**: agent-endpoint depth; experimentation visibility w/o head-on Statsig competition; Platform Eng wedge vs direct converged CTO/CDO buyer. Triage via IDEO Desirability/Feasibility/Viability — attribution desirable+feasible, viability hinges on converged-buyer test.

**Gap table verdicts**: unified API=Critical/Build; flag→outcome=Critical/Build; self-rollback=Major/Build; governed SSO/audit=Critical/Build; agent substrate=Major/Build; converged buyer=Major/Partner-GTM.
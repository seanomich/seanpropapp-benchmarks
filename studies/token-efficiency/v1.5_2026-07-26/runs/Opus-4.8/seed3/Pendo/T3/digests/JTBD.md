**DIGEST — Jobs To Be Done**

**Persona selection (B2B: 3 Buying Office, 4 User overlap, 1 Agentic/Integration):**
1. CPTO/CTO — Buying Office; only buyer owning both product+eng budget; consolidation thesis lives/dies here.
2. VP Product/Head of PM — Buying Office+User; largest budget pool (~$7B segment); Pendo core strength.
3. VP Engineering/Platform Lead — Buying Office+User; controls LaunchDarkly seam + second converging budget center.
4. Growth/Experimentation Lead — User; owns differentiated joint product (flags+behavioral outcomes); most contested value.
5. Platform/Integration Engineer — Agentic/Integration User; determines if combined SDK/data graph is real moat vs brittle glue.

**Primary JTBD (verbatim core):**
- CPTO: one platform spanning measure-build-release; prove feature ROI+velocity without raising spend. Trigger: aligned dual renewal + single-platform TCO + board/CFO consolidation mandate.
- VP Product: link flag rollout directly to adoption/outcome data; prioritize on evidence. Trigger: native flag-to-adoption linkage; analytics renewal.
- VP Eng: progressive delivery + governance tied to usage signals; cut rollback/incident risk. Trigger: measurement added without disrupting flag workflows; LD repricing.
- Growth Lead: flags + behavioral outcomes on one experiment surface. Trigger: unified readout beating Statsig/Amplitude on speed/trust at lower combined cost.
- Integration Eng: one API/IaC surface + unified data graph. Trigger: unified SDK + Terraform provider + shared event schema cutting maintenance.

**DECISIONS/JUDGMENTS (binding):**
- Moat requires single documented API + unified data graph (flag exposures joined natively to events) via SDKs/Terraform/webhooks; else "unified" is marketing only.
- Two-APIs-bolted = glue persists; API-first wins flags-as-AI-control-plane budget (today LaunchDarkly).
- Functional job (experimentation seam) is real, unowned, valuable to Growth+Integration Eng — necessary but NOT sufficient.
- Highest-budget/most-intense job (CPTO) is organizational, not technical: requires PM+eng budgets to converge under one buyer.
- KEY RISK: technically unified platform still bought as two tools → collapses cross-sell thesis and SOM to standalone retention.
- Deal solves capability problem; exposed on buyer-convergence problem — where value concentrates.
- VALIDATION GATE: shared-account penetration must precede underwriting.
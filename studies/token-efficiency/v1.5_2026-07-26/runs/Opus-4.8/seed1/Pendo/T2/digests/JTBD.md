## DIGEST: Jobs To Be Done

**Persona selection (5): 2 Buying Office, 2 User, 1 Agentic**
- CPO/VP Product (Buying Office, H) — largest budget pool, core Pendo buyer, owns "measure + experiment" thesis
- VP Engineering/Platform Eng (Buying Office, H) — net-new buyer deal must win; entire defensibility case rests here
- Product Manager (User, M) — highest-frequency daily user
- Senior/Platform Engineer (User, M) — LD's true user; defection risk + SDK loyalty
- Integration/DevTools Engineer (Agentic, M) — programmatic release governance; API/SDK moat

**JTBD by persona (Primary | Workaround | Switching/Defection trigger)**
- CPO: tie rollout→adoption/retention, prove feature ROI to board | manual LD-flag/Pendo/Amplitude spreadsheet reconciliation | renewal consolidation / board ROI demand / botched launch
- VP Eng: progressive delivery + instant kill-switch | standalone LD or AWS AppConfig/in-house | incident or consolidation mandate; distrust of product-suite ownership pushes to Statsig/Unleash
- PM: target+read adoption without eng ticket | file tickets, hand-stitch analytics | native flag+analytics in one UI
- Sr Engineer: SDK depth + clean targeting | LD SDKs embedded, Unleash fallback | moves only if combined entity preserves LD SDK quality/roadmap; **any degradation = defection**
- Integration Eng: governed programmatic flags+events in CI/CD + AI agents w/ audit trails | LD API/SDK + custom scripts | compliance/audit failure; agent-ready governance demand

**Decisions / Judgments (binding)**
- LD API/governance strong; **Pendo's API thinner → integration risk on analytics/guidance side, NOT flag side**
- Agentic confidence: **medium**; enterprise agent-driven release governance is early (demos, not deployed at scale)
- High-intensity *unmet* jobs = CPO closed loop + PM ticket dependency — both on budget Pendo already owns; deal addresses well
- Most intense pain (VP Eng safe-delivery, Sr Eng SDK-depth) **already fully served by standalone LD** → deal unlocks no new job; risks degrading a solved job = defection trigger
- Net read: deal strengthens hold on product org + adds defensible agentic/API moat, but does NOT make engineering want unified platform; **cross-sell stalls at org chart unless joint CTO sponsorship or experimentation convergence forces it**
- No live web access this session; budget pools/fit scores indicative estimates from prior ICP + Initial Framing modules
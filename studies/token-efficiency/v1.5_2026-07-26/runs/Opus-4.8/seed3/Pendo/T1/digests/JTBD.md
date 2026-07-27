**DIGEST — JTBD Module**

**Persona selection (B2B rule: 2 Buying Office, 2 User, 1 any):**
- VP Product/CPO — Buying Office; core Pendo wallet; product-analytics budget $8–10B; sponsor of unified loop.
- VP Eng/Platform — Buying Office; owns LaunchDarkly budget; gatekeeper to release-control wallet.
- Developer/Integration Eng — User; integration quality decides one-product-vs-two.
- Product Ops/Data Lead — User; daily operator turning flag+adoption into one answer.
- Growth/Experimentation PM — User (+1); Statsig collision point.

**JTBD per persona (job → workaround → switching trigger):**
- CPO: measure metric+adoption within hours → Pendo+flag tool+manual eng pulls in slides → renewal stack-up (Statsig/Amplitude/LD) or late-flagged release.
- VP Eng: progressive delivery + instant rollback → LD standalone, resists bundling → CFO/procurement consolidation mandate, only if release control not degraded.
- Developer: one SDK/event model for flags+analytics → custom middleware (LD→Pendo/warehouse, dbt) → genuinely unified SDK/API; else DIY glue, treats as two bills.
- Data Lead: one source linking flag exposure→adoption → Snowflake joins+BI → pre-joined exposure-to-adoption out of the box.
- Growth PM: flags+targeting+stat-sig in one flow → Statsig (free/low) or Optimizely → parity with Statsig at comparable price; else Statsig holds.

**DECISIONS / JUDGMENTS (binding):**
- Two best-funded jobs (CPO, VP Eng) already "good enough" via point tools; no acute unmet primary job to force switch.
- Genuinely unmet job = integration (pre-joined exposure→adoption truth), owned by Developer+Data Lead — who lack signing authority; value accrues where budget doesn't. **Binding risk.**
- Statsig already delivers PM's unified flow cheaper, compressing differentiation window.
- **Verdict:** defensibility improves ONLY if merged SDK creates closed "ship-to-measure" loop point tools can't replicate; shallow integration → workarounds persist → thesis collapses to cross-sell, not moat.
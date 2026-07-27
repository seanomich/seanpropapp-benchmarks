**DIGEST — Moat Deep Dive**

**Framework:** Hamilton Helmer's 7 Powers ([7powers.com](https://7powers.com)).

**7 Powers scores (1-5) / trend:**
- Switching Costs: **3** ↓ — only Power ≥3. Driven by LD SDKs embedded in dozens of languages, live release paths (Activity Moat, JTBD/Platform Engineer). Eroding: OSS (Unleash, Flagsmith) commoditizes flag CRUD; Code Cost Curve compresses implementation-complexity portion.
- Cornered Resource: **2** ↑ — flag-to-retention correlation dataset (needs combined LD+Pendo data); MVP 6-9 months out, unproven.
- Network Effects: **2** → — Pendo cross-client benchmarks improve modestly; Statsig has comparable native dataset, no bolt-on lag.
- Branding: **2** → — Pendo=PM trust, LD=eng trust, don't transfer combined; VP Eng skepticism of PM-owned vendor = live risk.
- Scale Economics: **1** →; Counter-Positioning: **1** → (Statsig, Harness/Split, SAP/WalkMe already bundling); Process Power: **1** → (compliance/audit-trail parity unresolved — flagged Critical gap).

**DIY/Agentic replication (Part B):** Basic flag toggle: High/Medium risk, 4-8wk parity, already free via OSS. Progressive delivery: Medium/Low-Medium, 3-6mo, gaps in audit logs/multi-region. Cross-client benchmarks: Low/Low, 12-24+mo, needs cross-org data volume. Correlation engine: Low/Low, 24-36mo, needs combined dataset Pendo hasn't finished. SDK trust: not DIY-buildable.

**Riskiest Assumptions (Part C):**
1. Integration keeps LD API/SDK independence, zero breaking changes; correlation layer strictly read-only; validated via 5-8 Platform Engineer prototypes, zero regressions.
2. VP Eng/Release leaders don't see Pendo ownership as velocity threat; churn <20%, 7/10 interviewed leaders show no hesitation; gates $150-200M SOM.
3. Correlation dataset must beat Statsig's native data quality to become durable Cornered Resource.

**Verdict:** One real, eroding moat (Switching Costs); thesis "plausible but unproven, not underwritable." Pendo founder-led (Todd Olson, since 2013); no prior evidence of deep technical integration at this level.
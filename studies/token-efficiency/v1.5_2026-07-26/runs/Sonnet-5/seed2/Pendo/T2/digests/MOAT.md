**DIGEST — Moat Deep Dive**

**Framework:** Hamilton Helmer's 7 Powers (7powers.com).

**Power scores (Pendo/LaunchDarkly combined entity):**
- Switching Costs: **3**, trend ↓ — ~7,500 combined accounts embed flags/SDKs in CI/CD; eroding via OpenFeature abstraction + AI-assisted rearchitecture.
- Cornered Resource: **3**, trend → — cross-client usage benchmarking data, genuine proprietary asset, "underexploited," static until productized.
- Branding: **2**, → — Pendo = category leader, LaunchDarkly = known name; no price premium/trust signal.
- Scale Economics: **2**, ↓ — no cost-to-serve advantage; AI compresses build costs for all.
- Process Power: **2**, → — SOC 2 Type II only (baseline); no regulated-enterprise audit trail/RBAC parity (Gap Analysis).
- Network Effects: **1**, → — none; benchmarking data is static, not compounding.
- Counter-Positioning: **1**, ↓ — Statsig ships unified analytics+flags+experimentation natively, no M&A integration burden.

**DIY Replication Risks (Part B):** flag toggle = High/High risk, days-weeks, already matched by OSS (Unleash, GrowthBook); targeting/RBAC/SSO = Medium/Low, 3-6mo/5-15 people; flag-to-usage correlation = Low/Low, 12-24mo even with AI; AI kill-switch = Low/Low, labs-stage industry-wide.

**Riskiest Assumptions (Part C):**
1. Unified SDK ships as real architecture in 12-24mo (not marketing bundling) — XL effort, unproven, no post-M&A integration track record evidence.
2. PM + platform-eng budgets merge into one buying motion — unvalidated; VP Eng resists (lock-in fear).
3. Benchmarking data gets productized AND LaunchDarkly (~5,000+)/Pendo (~2,500+) account overlap stays low — overlap undisclosed, flagged across 3 modules.

**Verdict:** 2/7 Powers at score 3, both unrealized — moderate-conviction, not strong; fundable if SDK/overlap derisk within 12mo, weak if either slips past 24mo.
## DIGEST: Gap Analysis

**FIGURES & TARGETS**
- MVP: <200ms latency, <2% false positives, single-metric rollback, 6-month ship (Q2 2027 end)
- Pricing: $40–80K entry; $10–20M Y1 (150–250 customers)
- Bundling premium: +20–30% vs. LD/Split.io
- Integrations (v1): Slack, Datadog, PagerDuty (top 3 only)
- Vision SLA: <3min detect, <2min rollback; deferred to post-MVP autonomy

**CRITICAL DECISIONS (LOAD-BEARING)**
- v1 scope: single-metric, rule-based anomaly (not ML), manual approval gates (not autonomous)
- Non-negotiables: <200ms latency, immutable append-only audit logs, Pendo integration, cryptographic compliance validation
- Defer to v1.1: full autonomy, ML, multi-metric policies, broad integrations, sub-100ms latency
- Kill-risk: latency >500ms → false positives → abandonment
- Gray zone: semi-autonomous (auto <5% impact; flag >5% for review)

**PRODUCTS & THREAT**
- Current: Pendo (analytics + basic flags); missing: anomaly engine, orchestration
- Threat: Unleash (DIY) commoditizes within 12 months if MVP misses
- Targets: regulated verticals, Fortune 500
- Competitors: Split.io (no behavioral), GitHub (no compliance); <20% overlap

**EFFORT TABLE** — Real-time pipeline (L), anomaly detection (M), Pendo integration (L), audit trails (S), manual→auto transition (M), top-3 integrations (M). **Critical path: pipeline + engine, 6–8 weeks.**

**VALIDATION GATE** — Cross-sell pilot (10 accts) confirms <5% defection by Q2 2027.
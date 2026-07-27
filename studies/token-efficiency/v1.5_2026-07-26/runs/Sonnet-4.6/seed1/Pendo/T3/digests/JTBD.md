**PERSONAS**
- **CPO/VP Product** (buying office) — primary Pendo buyer; cross-sell to experiment outcomes = highest-value bundled motion
- **VP Eng/Head of Platform** (buying office) — primary LaunchDarkly buyer; DORA metrics key value driver
- **PM** (key user) — daily cross-product workflow; integration quality determines genuine vs. co-billing verdict
- **Sr/Staff Engineer** (key user) — flag debt + SDK complexity drive/kill technical-layer adoption
- **AI Product Builder/Platform Eng** (agentic user) — highest-growth use case within 12 months; validates API-first architecture thesis

**SWITCHING TRIGGERS (verbatim)**
- CPO/VP Product: single dashboard linking flag state to NPS and adoption
- VP Eng: production incident caused by uncontrolled rollout
- PM: Pendo surfaces adoption data inline with flag configuration, context-switching to zero
- Sr/Staff Eng: stale-flag detection with automated ownership attribution baked into SDK
- AI Builder: native AI feature flag type — model version, prompt variant, safety threshold — cohort targeting via REST API

**DECISIONS / STRATEGIC JUDGMENTS**
- Expose dedicated API surface for AI feature gating as first-class product concept **within 12 months** to capture emerging spend before Statsig or Harness
- VP Eng primary JTBD (zero-downtime rollback) **already solved** pre-acquisition — bundle must prove incremental value to engineering buyer specifically, not only CPO side
- Two buying offices have structurally different switching triggers; conflating them risks: sold as vision, evaluated as two line items at renewal
- Central investor question: does analytics layer materially improve VP Eng's job?
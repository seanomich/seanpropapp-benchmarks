**DIGEST — Competitive Landscape**

*Confidence: low-moderate; no live 10-K/10-Q pull this run; Amplitude figures reflect general filing patterns, not verified current-quarter data.*

**Vendors (Direct/Adjacent/Emerging):**
- Harness (+Split.io, acq. 2022): only vendor bundling CI/CD+flags+experimentation+chaos eng today. No PX/analytics layer; pure eng-buyer, weak PM UX.
- Optimizely Feature Experimentation: flags+experimentation w/ CMS/DXP suite. Legacy CMS drags investment.
- Statsig: flags+experimentation+analytics, lightweight; acquired by OpenAI (2025) — AI-native signal, but standalone commitment to non-OpenAI customers uncertain.
- Open-source (Flagsmith, Unleash, OpenFeature-compliant): free/self-hosted, no analytics layer, needs in-house maintenance.
- AWS AppConfig: bundled AWS billing, minimal UI, no experimentation/analytics.
- Amplitude (NASDAQ: AMPL): best-in-class analytics/experimentation depth, low single-customer concentration historically; no flag layer; growth deceleration pressure noted.
- Contentsquare (+Heap, acq. 2023): session replay/behavioral depth beyond Pendo; no flag layer, enterprise-only, weaker PLG.
- **Pendo Row A (no LaunchDarkly)**: category-leading guidance/analytics/roadmapping; no release/flag layer, blind to rollout-causality (JTBD module).
- **Pendo Row B (+LaunchDarkly)**: only vendor spanning full ship-to-outcome loop IF genuine integration delivered, not bundling.

**DIY/Agentic threat (12–36mo):** Basic flag-toggling = Medium risk (DIY-buildable in weeks via Copilot/Cursor+OpenFeature+Postgres). Combined PX+release-causality product = Low-Medium (needs deep instrumentation, years of data). Agentic tools overall Low-Medium; 12-24+ month dwell time beyond single-team tools. Most vulnerable: basic toggles/rollouts/kill-switches (already commoditized). Hardest to replicate: Pendo's cross-client benchmarks, LaunchDarkly's AI Configs flywheel, genuine flag-to-outcome model. Full-replacement threshold: 2-3 years, contingent on Pendo shipping real integration.

**Position assessment:** Right to win = data asset (cross-client/longitudinal benchmarks) + PM workflow. Biggest gap: Harness already sells working combined-suite today; Pendo/LaunchDarkly integration unproven. Beachhead: mid-market cross-sell segment w/ account overlap (TAM module's highest-accessibility segment). Critical imperative: ship real flag-to-outcome integration fast to pre-empt Platform Engineer defection to OpenFeature and outpace Harness's head start — else the bundle itself becomes replicable.
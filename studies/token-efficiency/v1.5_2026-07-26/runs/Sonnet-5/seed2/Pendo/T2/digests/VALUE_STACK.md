**DIGEST: Value Stack**

**Chain (pre-LaunchDarkly integration):** Cloud infra (AWS/Azure/GCP, ~$200B+) → Foundation models/AI coding tools (Anthropic, OpenAI, GitHub Copilot, ~$20-30B) → Horizontal platforms/standards (OpenFeature, CNCF-backed, minimal direct revenue) → Vendor layer (Pendo, LaunchDarkly, Statsig, Split/Harness, OSS: Unleash/GrowthBook; category ~$10-12B) → End Customer (PM+eng orgs, pay $15K-$80K/yr).

**Value capture table (24-mo outlook):**
- End Customer: receives $150-250M avoided incident cost/velocity gains — buyer power rises
- Internal IT/DIY: displaces entry-tier spend — Loser for Pendo
- Commodity OSS/hyperscaler flags: near-zero paid capture — Winner (adoption)/Loser (pricing)
- Statsig: fast-growing, single-codebase advantage — Winner
- Pendo+LaunchDarkly: ~7,500 combined accounts — Contested, wins only if unified SDK ships
- OpenFeature: low revenue, erodes lock-in — Winner (adoption)
- Foundation models/AI coding: captures redirected spend — Winner
- Cloud infra: usage-based capture — Winner

**Judgment:** Pendo = "Commodity Application SaaS with aspirations," not "Vertical SaaS with Real Moat." Real moat candidate = cross-client usage benchmarking data (underexploited). LaunchDarkly acquisition = bid for System-of-Record status; **unearned until unified SDK ships**.

**Cost Curve:** code cost halves ~12mo (GenAI-driven). Commoditizing: boolean flags, rollouts, SDK instrumentation, basic dashboards. Appreciating: cross-client benchmarking data, enterprise governance/RBAC/audit, unified event schema.

**Timeline risk:** 12mo — entry-tier pricing compression (underway). 24mo — if unified SDK unshipped, Statsig becomes default reference. 36mo — absent benchmarking product + governance layer, risk of being seen as "two billing lines."

**Winners:** cloud/model providers, OpenFeature, Statsig-type natively-unified challengers, buyers.
**Losers:** moat-less commodity flag vendors, DIY-only teams hitting maintenance ceiling; Pendo/LD joins losers if unification stalls.

**Jevons:** cheaper code expands total category demand (~15-20% growth, per TAM module) but doesn't guarantee Pendo capture — favors OSS/hyperscaler/Statsig absent proprietary data, governance, shipped unified SDK.
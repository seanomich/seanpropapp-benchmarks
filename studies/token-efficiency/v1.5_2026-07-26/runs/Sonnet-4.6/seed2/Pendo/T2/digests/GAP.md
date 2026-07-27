**GAP ANALYSIS DIGEST**

**Structural Finding**
Gap is architectural, not UI/roadmap. Two separate SDKs, data models, no native integration. Combined platform = pricing bundle until schema gap closes.

**Critical Gaps**
- Native shared event schema: XL, 12–18 months. LaunchDarkly: server-side, sub-100ms streaming. Pendo: client-side batch lag. True real-time correlation requires infrastructure re-architecture on both sides.
- PM self-serve flag controls in Pendo UI: L, 6–9 months. Risk: engineering orgs may block PM flag access for release safety — no product decision resolves this conflict. Leaves Amara Osei press-release quote unsupported.
- Unified GTM / joint CTO-CPO coverage: M, 3–6 months. Separate quotas + misaligned incentives block cross-sell even if product ships. $50–80M incremental ARR Year 2 target unreachable without this.

**v1 Non-Negotiables (MSP)**
1. Bundled contract, consolidated billing
2. Flag event ingestion via webhook (native schema = v2)
3. Unified account coverage, one CSM, one renewal
4. Renewal pricing at parity or better

Absence of any → no incremental retention; thesis fails at first renewal cycle.

**Cut to v2/v3**
- v2: Native shared data model; PM self-serve flag controls; real-time flag-to-analytics correlation
- v3: FinTech compliance audit trail; agentic API / CI-CD layer

**Open Decision (flag for product leadership)**
Lightweight shared rollout dashboard (M, 3–4 months, no true native join): credible interim proof point vs. distraction from schema investment?

**Exit Multiple**
Current est. 8–12× (analytics SaaS). Target 14–18× (platform infrastructure). Shift contingent on closing all critical gaps above.

**Overlap accounts today:** ~1,400. **2028 target:** 5,000+ teams.
**ENTITIES:** Pendo, LaunchDarkly, Statsig; VP Engineering + VP Product (dual-buyer)

**REVENUE & MULTIPLES**
- Cross-sell Year 1: $10–15M ARR — does NOT require unified data layer or trigger engine
- Platform multiple re-rating 4–6x → 8–12x ARR — DOES require both
- MSP warm-account contract estimate: $150–200K combined

**V1 NON-NEGOTIABLES**
- Cross-sell overlay: Pendo AEs introduce LaunchDarkly to engineering counterparts
- Flag-cohort connector: LaunchDarkly variant state as Pendo analytics filter via API join (not data-model rebuild)
- Single contract / consolidated billing
- Joint onboarding docs for dual-buyer pair

**CUT FROM V1:** trigger engine, automated rollback, unified data layer, AI governance layer, unified pricing tier (validate after 50 cross-sell conversions)

**TIMELINES & DEADLINES**
- Connector: 6 months post-close
- Unified query surface: 12 months — slippage past 12 months cedes positioning to Statsig
- Platform full build: 24 months
- Technical scoping session (engineering leads, both companies): within 60 days of close
- AI governance layer validation: after 12 months of AI Platform Engineer traction

**DECISION: Gray Zone — Unified Query Surface**
If engineering complexity pushes delivery to 18 months: ship partial connector labeled "unified" (risk: technically literate VPE buyers call it a marketing claim) OR hold for genuine single-query surface (risk: Statsig wins positioning window). Resolved in 60-day scoping session, not post-integration planning.

**GAP SEVERITY RULINGS**
- Unified data layer: XL, Critical, not blocking v1
- Trigger engine: XL, Critical, not blocking v1; blocks platform multiple
- Unified query surface: L, Critical, blocks v1 differentiation claim vs. Statsig
- Single contract/SKU: M, Major, primary cross-sell friction — ship 3–6 months
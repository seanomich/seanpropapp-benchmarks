**DIGEST: Gap Analysis**

**VIABILITY ASSERTION**
Deal viable ONLY IF: <150ms latency integration AND consolidation proves friction-reduction faster than competitors (12–18mo window before Statsig/Split.io converge).

**CRITICAL FIGURES**
- Latency: <150ms median (kill: >300ms)
- Scale: 1K–5K flags/sec
- Bundled discount: 15–20%
- Cross-sell target: 25–35% ($200–300M Year 1 at stake)
- Ship Q4 2028; 100+ customers by Q2 2029 (defensibility threshold)
- Exit multiple risk: 12–15x → 10–11x if beaten to market
- Concierge cohort: 50 customers

**v1 MUST-SHIP**
- Full LaunchDarkly suite (SDKs, rollouts, A/B, audit, kill switches)
- Native Pendo integration: flag state → cohort analysis, adoption curves, rollout dashboards
- <150ms latency at 1K–5K ops/sec
- Single console: flag state + adoption metrics
- SOC 2 compliance (HIPAA/FedRAMP v1.5)

**v1 CUTS**
- SDK rewrite, AI recommendations, real-time MAB, CI/CD integration, backward-compat, mobile/edge

**NON-NEGOTIABLES**
- Native flag-to-adoption flow (vs. bolted-on)
- <150ms latency
- Unified console
- Single-vendor discount

**VALIDATION GAPS & KILL CRITERIA**

1. **API Latency** (L, 6–8mo): "Wrapped" integration → engineers defect to composition. Prototype month 2, stress-test month 4. **Kill: >300ms**.

2. **Narrative Validation** (S, 2–4wks): "Adoption velocity" unproven; customers may prioritize cost/compliance, missing 25–35% cross-sell. Interview 8 LaunchDarkly + 5 Pendo users by week 2. **Kill: <60% cite adoption visibility top-2 driver**.

3. **Competitive Timing** (XL, uncontrollable): Statsig/Split.io converging; exit multiple 12–15x → 10–11x. Must ship Q4 2028, land 100+ by Q2 2029.

4. **Platform Engineer Stickiness** (M, 3–4mo): Poor API design → switch costs evaporate. Clean API month 1, feedback loop months 2–4.

**GRAY ZONE** (team decides): Advanced audit trails; real-time statistics rigor vs. MVP sufficiency.
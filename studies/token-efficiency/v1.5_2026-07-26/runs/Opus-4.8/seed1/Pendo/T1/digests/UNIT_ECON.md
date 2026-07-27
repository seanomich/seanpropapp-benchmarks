# DIGEST: Unit Economics

**Value Creation**
- Core value = closed loop tying flag-gated rollout to measured adoption/retention/revenue in one governed system. NOT toggling or analytics alone.
- ICP: enterprise digital-native. Outcomes (illustrative): release→validated-impact weeks→days; lower change-failure via kill-switch + attribution; remove one vendor + stitching labor.
- Customer at 200–500 releases/yr: removes est 1–2 eng FTEs (est $200K–400K loaded) + protected revenue.
- DECISION: prize = multiple expansion; defended loop prices above two commoditizing point products. As two-SKU bundle, value collapses to sum of two eroding parts.

**Cost to Serve** (indicative)
- Cost drivers: (1) low-latency flag SDK eval infra + edge/CDN (dominant, reliability-sensitive); (2) event ingestion/storage/processing; (3) enterprise support/CSM; (4) onboarding/integration services; (5) cloud + model-inference if agentic gating ships.
- SDK-eval cost scales with request volume NOT seats → seat pricing decouples revenue from cost driver. Analytics cost scales with MAU/events.
- Blended gross margin est 70–78% (below pure-analytics).

**Pricing Mechanic (DECISION)**
- Two-axis: platform base fee (governance, RBAC, audit, support) + usage meter on flag evals / MTUs. Premium tier gated on closed-loop (flag-to-outcome dashboards, benchmark data).
- Base fee monetizes enterprise layer DIY can't replicate cheaply; defends vs Statsig usage-only floor.
- AVOID seat-pricing the loop (invites seat-minimization, decouples from cost driver).

**Pricing Comparison / Positioning (DECISION)**
- LaunchDarkly: per-seat + usage; enterprise est $1K+/seat/yr → six figures. Statsig: warehouse-native, free tier, low usage = margin trap. Amplitude/Mixpanel: event/MTU. OSS (Unleash, Flagsmith) + AWS AppConfig: near-zero license. Pendo today: seat/MAU.
- POSITIONING: premium-to-parity on governed closed loop; explicitly NOT competing on commodity flag/analytics floor (declared margin trap). Justify via governance, kill-switch trust, proprietary release-to-outcome dataset.

**Scenario Analysis** (Yr1 incremental loop/cross-sell ARR; blended est $80K–250K ACV)
- Conservative ($80K ACV): 10/25/50 cust = $0.8M / $2.0M / $4.0M.
- Base ($150K ACV): = $1.5M / $3.75M / $7.5M.
- Optimistic ($250K ACV): = $2.5M / $6.25M / $12.5M.
- Incremental only; total combined ARR today est $250–350M. Depend entirely on attach rate (load-bearing unknown).

**Migration Path (DECISION)**
- (1) Grandfather seat contracts at renewal; new model additive premium tier, no forced re-paper. (2) Price first-year flat-to-up (no down-sell); upsell = removed stitching labor. (3) Sell loop as priced add-on to shared accounts (two-SKU connected offer); defer single-SKU consolidation until signal proven. (4) Usage floors/commitments vs MTU seasonality.
- Cannibalization low: meter monetizes net-new usage, not existing seats.

**Key Unknowns**
- Attach rate (the load-bearing unvalidated figure). Stated WTP discounted 30–50% (SAY/DO). Actual GM + SDK cost/M evals; LD/Pendo separate ACV+NRR; loop onboarding cost (repeatable vs bespoke); Statsig floor + OSS defection take rate; MTU/eval volume distribution.
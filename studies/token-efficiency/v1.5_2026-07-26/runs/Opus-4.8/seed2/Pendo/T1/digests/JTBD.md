**DIGEST — Jobs To Be Done**

**Personas selected (B2B rules: 2+ Buying Office, 2+ User, 1 flex)**
- VP Eng / Head of Platform — Buying Office, Fit 5; core LaunchDarkly economic buyer; owns release-governance + usage-based spend.
- CPO / VP Product — Buying Office, Fit 5; core Pendo economic buyer; owns adoption/analytics/roadmap ROI.
- CPTO / Digital-Transformation Leader — Buying Office, Fit 4; the single dual-budget buyer the combined thesis depends on; included to stress-test.
- Platform / DevOps Engineer — User, Fit 4; daily LaunchDarkly operator.
- Product Ops / Adoption Manager — User, Fit 4; daily Pendo operator.

**Core JTBD (load-bearing)**
- VP Eng: ship risky release → progressive rollout + instant kill → decouple deploy from release. Trigger: LD renewal pricing pain or consolidation mandate.
- CPO: launch feature → prove adoption/impact → justify R&D to board. Trigger: board R&D ROI demand or bundling lowers blended cost.
- CPTO: own full lifecycle → one governed release-to-adoption view. Trigger: consolidation directive or high-profile failed launch. May not exist below enterprise.
- DevOps: gate rollout → reliable targeting + fast flag cleanup. Trigger: SDK reliability/latency or cheaper OSS stack (Unleash, Flagsmith).
- Product Ops: feature ships → see adoption/drop-off → drive in-app guidance. Trigger: seat/MAU cost scrutiny or proof release-aware data is better.

**DECISIONS / JUDGMENTS (must stay consistent)**
- Two highest-intensity, best-funded jobs (VP Eng "ship without breaking prod"; CPO "prove R&D ROI") are real, separately fundable, held by DISTINCT buyers; neither hires one platform for both.
- Acquisition only solves right problem IF CPTO exists with budget authority over both Eng + Product — central unverified assumption, likely absent below enterprise.
- "Release-to-adoption lifecycle" = vision narrative for standalone VP Eng/CPO, NOT a job paid for today.
- Validated wedge (narrower): release-aware adoption data for Product Ops/Product leaders (which feature shipped, to whom, what uptake) — currently manual Eng↔Product coordination. Feature-level integration benefit, NOT platform-scale thesis.
- Threshold: if cross-sell attach <15–20%, combination = two strong point tools sold to adjacent buyers who don't share a wallet.
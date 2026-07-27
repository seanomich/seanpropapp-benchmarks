# DIGEST: Moat Deep Dive

**Framework:** Helmer's 7 Powers (durable competitive advantage, scored 1–5).

**7 Powers scores (Pendo post-LaunchDarkly):**
- Switching Costs: **3** → (LaunchDarkly flags gate production rollback; Pendo adds moderate lock-in)
- Process Power: **3** → (edge-delivery reliability, instant rollback at enterprise scale)
- Branding: **2** → (no 2–3x premium; buyers cross-shop)
- Counter-Positioning: **2** ↑ (unified "ship-to-measure" loop; but Statsig already fuses flags+analytics+experimentation)
- Scale Economics: **2** →
- Network Effects: **2** ↑ (cross-client benchmarks only)
- Cornered Resource: **1** ↑ (pre-joined exposure-to-adoption dataset; merged SDK unbuilt)

**Decisions/judgments (load-bearing):**
- Only 2 Powers clear bar (≥3), both from LaunchDarkly, not Pendo. Moderately defensible business resting on target embeddedness.
- Cornered Resource (pre-joined longitudinal exposure-to-adoption dataset) = entire thesis upside AND risk; scores 1 (doesn't exist). If built + adopted as default release instrumentation → becomes the one durable 3–4 Power.

**Moat-type mapping:** Activity Moat→Switching Costs; Speed/Accountability→Process Power; Complexity→both; Proprietary Data→Cornered Resource + Network Effects.

**Part B — DIY replication (vs Pendo):** flag serving 3–6mo; analytics 6–12mo; exposure-to-adoption join 12–24mo (the moat, Med-High risk); enterprise governance/audit 18–36mo. Build-vs-buy framing: not "can we replicate features" but whether undifferentiated release plumbing is best use of 5–15 scarcest engineers for 2yr (O'Neill, Build vs Buy).

**Part C — Riskiest assumptions (must be true):**
1. Merged SDK genuinely unifies flag+event model as default release path; if shallow → deal collapses to cross-sell at point-tool multiples. Load-bearing across all modules.
2. Two buyer wallets bridge to one decision (or CFO forces bundle); else SAM compresses to Pendo's reach, Cornered Resource never accumulates.
3. Statsig (OpenAI-backed) doesn't commoditize joined offering within 24 months.

**Credibility:** Moderate. Pendo ~$2.6B (2021 mark). Integration = Effort XL. Require paid integration pilot proving dataset before close.
# DIGEST — Moat Deep Dive (Pendo + LaunchDarkly)

**7 Powers scores (1-5, trend):**
- Switching Costs: **3 ↓** — flags in CI/CD, analytics embedded, reconciled IDs; data-rooted durable, implementation-rooted eroding (Code Cost Curve, AI rearchitecture). Covers Activity Moat.
- Cornered Resource: **2 ↑** — release-to-outcome dataset latent/unbuilt; scores <3 until data models fused into one queryable object. Up only if fusion ships 12-24mo.
- Process Power: **2 →** — audit/RBAC/approval/certification; replicable (Statsig, Amplitude maturing).
- Counter-Positioning: **2 →** — Amplitude, Harness already bundle flags+analytics; no forced trade-off.
- Scale Economics: **2 →** — no unmatchable per-unit edge; GTM mid-tier.
- Branding: **2 →** — no 2-3x premium; fast-follower into Statsig-defined market.
- Network Effects: **1 →** — none today; benchmark/data-network hypothetical.

**Read:** One-Power business (Switching Costs) + conditional path to second (Cornered Resource). Not structurally fortified.

**Replication:** Flags = High/High DIY risk, weeks (OpenFeature near-free). Unified release-to-outcome graph = Low/Low risk, 24-36mo. CIO pitch: buy governed delivery layer + audit surface; build only the join if proprietary advantage. Caveat: if you only need flags, don't buy.

**Riskiest assumptions (must be true):**
1. Single budget owner (CTO/Dir Product Ops) funds both — else flat consolidation, synergy collapses.
2. Unified graph built → one CFO-underwritable flag-to-revenue number in 12-24mo — else two commodity apps.
3. Pendo defends premium vs Statsig/Amplitude bundling; OpenFeature commoditizes flags within 12mo.

**Valuations:** Pendo est **$2.6B**, LaunchDarkly est **$3B** (2021), softer market.
**Verdict:** Underwrite base case; price graph as optionality; gate premium on cross-buyer win-rate test.
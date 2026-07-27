# DIGEST — Unit Economics

**Value Creation**
- Core value = durable engineering throughput on large codebases, NOT autocomplete (commoditized, halving cost/yr per Code Cost Curve).
- CFO-defensible delta: est 2x working software shipped at constant headcount; merge-cycle time −est ⅓; onboarding weeks→days.
- Buyer math: 1 backfilled senior eng avoided = est $150K–250K fully loaded/yr/team. 200-eng org @ 10–15% throughput gain = est $3–7M/yr.
- Caveat: delta is anecdotal (hypothesis); must beat bundled Copilot at near-zero marginal cost.
- 2nd value pool (unbuilt): governed AI-authorship ledger = converts CISO veto into buyer; prices like infrastructure (compliance/risk, not productivity).

**Cost to Serve** (indicative, unvalidated)
- Inference = dominant variable cost; Cursor rents frontier models from Anthropic/OpenAI (structural margin risk). Multi-model routing claimed −est 15%+ token cost. Heavy-user inference can exceed seat revenue absent routing.
- Compute/indexing scales with repo size (2M-line customers).
- Support/onboarding modest vs inference.
- Governance/private-inference (future): VPC/single-tenant = material margin drag (Effort XL).
- No public COGS/seat exists. Blended GM hypothesized >60% at Business tier ONLY if routing holds + heavy/light mix. Unverified.

**Pricing Mechanic — DECISION: 3-part, prices like infrastructure not seats**
1. Platform access fee per active engineer (predictable floor + generous inference allowance).
2. Metered inference pass-through with margin above allowance.
3. Governance/audit tier priced per organization (not seat), CISO-owned, expansion-priced.

**Pricing Comparison — DECISION: premium-to-parity on seat, premium on governance**
- Benchmarks: Copilot $10–39/user/mo (anchor); Windsurf est $15–60; JetBrains bundled; CLIs token-priced. Cursor today est $20 Pro + Business/Enterprise seat+usage.
- Hold Business at est $40+/seat/mo (validation threshold); justify via velocity + governance, do not race Copilot floor.

**Scenario Analysis** (Yr1 incremental ARR; avg account = 300 eng; layers on existing nine-figure base)
- Conservative est $150K/acct → $1.5M/$3.75M/$7.5M (10/25/50 cust)
- Base est $400K → $4M/$10M/$20M
- Optimistic est $750K → $7.5M/$18.75M/$37.5M

**Migration Path — DECISION: extend, not cliff**
1. Grandfather seats at renewal, not mid-term.
2. Bundle inference allowance into current price; overage only above generous thresholds.
3. Governance = net-new upsell (additive ARR).
4. Convert at renewal to platform fee + metering using realized usage.
- Cannibalization risk = light users; offset by heavy users priced to cost.

**Open Questions:** inference COGS/seat & blended GM post-routing; enterprise-vs-prosumer split & cohort NRR; Van Westendorp median Business price vs $40; allowance threshold splitting profitable/negative users; CISO org-fee WTP & min ledger depth; telemetry productivity delta vs Copilot; VPC margin drag per regulated account.
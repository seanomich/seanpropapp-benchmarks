- **Subject:** Proposition analysis — Pendo (Raleigh NC; founded 2013; last private val est $2.6B in 2021) hypothetical acquisition of LaunchDarkly (Oakland; founded 2014; est $100M+ ARR; est $3B val 2021). No deal announced/verified; first-pass stress test on public inputs.
- **Profiles:** Pendo = B2B product-experience platform (product analytics, in-app guidance, feedback), bought by product leaders. LaunchDarkly = feature management/flags leader, bought by eng/platform teams; extended into experimentation + observability via Highlight.io acquisition.
- **Thesis:** Combine LD release-control + Pendo measure/guide → own "ship→measure→guide→experiment" loop; bridge product-eng divide.
- **Window:** 12–24 months. Statsig (OpenAI acquired Sept 2025) fuses flags+analytics+experimentation in one SDK, aggressive usage pricing.
- **Core JTBD:** VP Product/CPO proves in hours (not weeks) whether a shipped feature drove adoption. Today pays twice: 0.5–1.5 FTE @ est $180K each building DIY glue (LD flag exposure ↔ Pendo/Amplitude data via Snowflake+dbt).
- **Differentiator (structural):** pre-joined longitudinal exposure-to-adoption dataset; unified SDK, shared identity, out-of-box "exposure cohort" view refreshed <hours; LD instant rollback + edge fidelity preserved. Statsig/Amplitude/standalone LD can't ship it OOB.

**DECISIONS — Conditions for Approval (must hold):**
- Merged-SDK feasibility confirmed by independent review; 3 of 5 paid pilots delete DIY glue + adopt unified SDK as default release path.
- Pre-joined query returns <1 hour (vs multi-day SQL); Data Leads trust result.
- ≥40% interviewed accounts confirm single budget owner OR CFO/procurement renewal-bundle mandate.
- Combined ARR verified within ±10% of est $300–400M; overlap quantified; blended gross margin holds 70–78%.
- First-year platform ACV ≥ est $150K base case; sales cycle <4–5 months.

**Disqualifying findings:** merged SDK infeasible/rejected within 24mo (→ cross-sell, point-tool multiples); budgets permanently siloed, no CFO lever (SAM compresses to Pendo analytics reach); gross margin structurally <70% floor (→ infra multiples).

**Numbers Spine:**
- TAM est $12–15B today, 18–22% CAGR → est $30B+ by 2030. SAM est $4–6B (35–40% TAM). SOM est $150–300M incremental ARR over 12–24mo (planning number). Combined ARR today est $300–400M.
- Yr1 incremental platform-uplift ARR (10/25/50 accounts): Conservative $80K ACV → $0.8M/$2.0M/$4.0M; Base $150K → $1.5M/$3.75M/$7.5M; Optimistic $250K → $2.5M/$6.25M/$12.5M.
- Blended gross margin 70–78% (vs best-in-class 80%+). Deleted DIY glue est $90–270K/account/yr; consolidate 2–4 contracts @ est $40–200K each. CAC/LTV estimates only. M&A clearing price pending data room (A1).

**Moat (Helmer 7 Powers, 1–5):** Only 2 clear bar, both from LD — Switching Costs 3 (flags gate production rollback), Process Power 3 (edge-delivery + instant rollback). Cornered Resource = 1 today (merged SDK unbuilt), only candidate to reach 3–4 in 3yrs IF SDK ships + adopted as default. Moat is building, not held; conditional on real integration depth. Amplitude NRR softened to ~100% = point-tool default if dataset absent.

**Critical Bet:** Pendo builds genuinely merged SDK (one identity + event model), shipped <24mo, adopted as default release path — not thin bolt-together. Effort XL integration; paid integration pilot proving dataset before close = non-negotiable.

**Ugly truth:** Both best-funded jobs (CPO, VP Eng) already "good enough" served by point tools — no acute unmet primary job forcing switch; genuinely unmet job (pre-joined join) owned by Developers/Data Leads who lack signing authority.

**Next 30 Days actions (owner → gate):**
- A1 audited financials/data room → ARR ±10% of $300–400M, overlap quantified.
- A2 independent merged-SDK feasibility review (Effort XL) → credible 24mo path to one identity/event schema.
- A3 3–5 paid pilots, consolidation-pressured mid-market B2B SaaS (500–2,000 employees) → 3/5 delete DIY glue + trust sub-hour queries.
- A4 10–15 Statsig win/loss interviews (segments 1 & 4) → premium-pricing evidence + Statsig governance gaps; sets valuation discount.
- A5 12–15 CPO/VP Eng/CFO interview triads → ≥40% confirm single budget owner/renewal-bundle.
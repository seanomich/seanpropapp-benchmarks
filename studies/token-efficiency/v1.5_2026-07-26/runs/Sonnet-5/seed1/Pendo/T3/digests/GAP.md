## DIGEST — Gap Analysis Module

**Verdict:** Gap is major, not fundamental. No invention risk — core assets exist in both products; risk is integration/productization + cross-org trust.

**Missing core asset:** unified flag-to-outcome data model (LaunchDarkly flag-exposure ↔ Pendo adoption/usage/sentiment) — does not exist today.

**Critical path (parallel tracks):**
1. Build reporting layer
2. Prove to VP Engineering/Release Engineering that LaunchDarkly API/SLA won't degrade post-close

**MSP (Minimum Sellable Product):**
- IN: read-only cross-product reporting (flag-exposure cohorts → Pendo metrics); scoped to dual-product accounts; SSO/account linking; exportable dashboard; LD product/API/pricing untouched
- OUT: automated scale/kill governance workflow, revenue-attribution modeling, AI Configs/LLM governance, unified/repriced bundle
- Bar: customer retires/scales one feature decision within weeks using MSP alone

**Critical gaps (effort/risk):**
- Unified data model — Effort L; risk: LD event schema vs Pendo analytics model may not reconcile in 1–2 quarters; fallback = manual CSV export (loses "weeks" claim)
- API/SLA independence guarantee — Effort S/M (contractual/org, not technical); largest viability threat; without it, churn to Statsig/Harness/Split before launch; NOT skippable
- Automated governance workflow — Effort XL; defers cleanly to v2
- Account/budget overlap validation — Effort S (diligence); if overlap lower than assumed, ARR case shrinks; gates GTM scaling, not MSP launch

**Non-negotiable for v1:** working read-only reporting; pre-close contractual LD API/SLA commitment; ≥1 credible pilot (feature retired/scaled within weeks).
**Cut from v1:** governance workflow, ROI modeling, AI Configs integration, bundled/repriced packaging.
**Gray zone (unresolved):** self-serve vs white-glove rollout; SOC2/data-residency in MSP scope now vs v2; timing of VP Engineering outreach (premature framing risks hardening resistance).

**Gap table (claim → severity → action):**
| Claim | Severity | Action |
|---|---|---|
| Reporting live in 30 days of opt-in | Critical | Build |
| Governance workflow live in 1 quarter | Critical | Build |
| LD API/SLA unchanged | Major | Partner (contractual) |
| $150–250M incremental ARR / 24mo | Major | Buy/verify |
| Premium add-on pricing accepted | Minor–Major | Build (pricing test) |
# DIGEST: Unit Economics Module

## VALUE & ROI
- **Core value driver:** Incident avoidance + velocity preservation. System auto-rolls back on >5% conversion drop, eliminating 15-20 min human detection delay.
- **Quantified impact:** 60% incident reduction (4-8/quarter → 1-2); incident cost $500K-$2M each.
- **ROI:** $80K annual platform cost = **6-25x return** ($500K-$2M avoided + 2-4 weeks product velocity).

## COST TO SERVE
- **Estimated per-customer annual cost:** $14-25K (analytics pipeline $3-5K, anomaly detection $2-3K, integration $5-10K, support $3-5K, third-party $1-2K).
- **Gross margin at $60K ASP:** 70-80%. **FLAG:** ML tuning cost speculative; if >$5K/customer, margin drops to 65%.

## PRICING DECISIONS (EXPLICIT)
- **REJECT:** Per-flag, per-seat models (commoditized).
- **ADOPT:** Value-based pricing, tied to incident reduction guarantees.
- **THREE-TIER STRUCTURE:**
  - Tier 1 (SaaS, <1K engineers): **$40K/year** (single-metric rollback, segment visibility, 5-day audit)
  - Tier 2 (Enterprise, 1K-5K engineers): **$80K/year** (multi-metric rules, 90-day audit, dedicated success)
  - Tier 3 (Regulated, 2K+ engineers): **$120-150K/year** (cryptographic audit, SOC2/HIPAA compliance co-delivery, quarterly reviews)
- **Rationale:** Aligns procurement (incident reduction, not flags); captures 15-25% premium vs. standalone LaunchDarkly ($50-100K).

## MARKET POSITIONING
- Premium to Split.io (15-30%); parity/alternative to Optimizely (same price, sharper focus on deployment safety vs. experimentation).

## SCENARIOS (Y1, 3-4 month sales cycle)
| Scenario | Customers | ASP | Y1 ARR |
|---|---|---|---|
| Conservative | 12 | $60K | $720K |
| Base | 30 | $80K | $2.4M |
| Optimistic | 60 | $100K | $6M |

**NRR:** 20-25% (bundling expansion + tier upsell). **LTV:** $340K-$500K; **CAC:** $8-12K; **Payback:** 10-15 months.

## MIGRATION STRATEGY (EXPLICIT DECISIONS)
- **Grandfather existing LD customers:** Current rate for 12 months post-close. Cost: $5-15M deferred revenue (churn risk mitigation).
- **New Pendo logos:** Bundle at Tier 1 ($40K). Target: 1,500+ non-LD Pendo customers.
- **Overlap cases (100-150):** Bundled upgrade at **$40K consolidated** ($60-80K discrete) over 6 months.
- **Upsell cadence:** M6+ launch Tier 2 to >10 deploys/week customers. Target 20-30% of base by Y2.

## REVENUE & ASSUMPTIONS
- **Cross-sell target:** 10% of 2,000 Pendo base = 200 customers.
- **Customer overlap:** 10-20% (LD ∩ Pendo). **800 LD enterprise customers @ $50-100K/year; 2,000+ Pendo customers.**
- **Base case adoption:** 15% cross-sell, <5% churn, 80% bundling adoption.
- **Y1 net-new ARR:** $2-4M (30-40 new + bundled transitions). **Y2 cumulative:** $8-15M.

## OPEN QUESTIONS FOR VALIDATION
1. Current Pendo flags module adoption rate (<40% / 60%+)?
2. Geographic/segment breakdown of LD ∩ Pendo overlap?
3. LaunchDarkly actual ASP, discounting, NRR by segment?
4. Pendo's empirical cost-per-customer for enterprise success/compliance?
5. False-positive tolerance threshold for autonomous rollback (manual gates required)?
6. Bundling defense if Datadog/New Relic begin offering flags + analytics within 12 months?
7. Churn sensitivity if overlap = 30% and bundling churn = 8%?
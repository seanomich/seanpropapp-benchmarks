**Value Creation Analysis**

Per prior JTBD/Value Stack findings, the highest-value activity is overnight staffing-gap coverage and fall-response latency reduction, not physical assistance (excluded from scope). Quantified value pools, both indicative:
- Senior living: avoided overtime/agency-staffing premium for unfilled overnight shifts. If agency differential runs est $15-25/hr above base CNA wage across 2-3 chronically unfilled overnight shifts/week, avoided cost is roughly est $50K-90K/year per facility (indicative; needs real facility staffing-cost data).
- Family/DTC: avoided private overnight aide cost (>$4,000/month, per Thomas Reyes quote). This is stated WTP, not revealed spend, a SAY/DO gap per methodology, and should be discounted until pilot billing data exists.

**Cost to Serve**

No Optimus elder-care deployment exists, so all figures below are indicative based on public information and adjacent-market benchmarks (Diligent Moxi, Amazon Astro), not Tesla cost data. Flagging heavily for validation:

| Cost element | Indicative est | Basis/assumption |
|---|---|---|
| Hardware BOM/assembly (home-safe variant) | $10K-20K/unit | Tesla auto cost curve; no home-use variant built yet |
| Field service/maintenance | $2K-4K/unit/yr | Benchmarked to hospital RaaS opex (Moxi); no Tesla org exists |
| Teleop/monitoring backend | $3K-6K/unit/yr | MSP allows teleop fallback yr1 (Gap Analysis); labor-heavy, not compute-heavy |
| Insurance/liability | Unpriced | Elder-care physical-presence liability; no underwriting precedent |
| Regulatory/compliance | Unpriced, one-time + ongoing | Monitoring-only classification defense, legal |
| Onboarding/change mgmt | $1K-2K/unit (one-time) | 2-3wk CNA training per Future PR; steepest adoption barrier (JTBD) |

Rough fully-loaded cost to serve: est $15K-30K/unit in year 1, dominated by field service and teleop labor rather than hardware, the inverse of a typical SaaS cost curve where infrastructure is cheap and services are expensive. This is the single largest unvalidated number in the analysis.

**Pricing Mechanic Design**

Given physical-operational value chain and no proven autonomous manipulation, a Robots-as-a-Service (RaaS) lease is more defensible than a one-time hardware sale:
- Monthly per-unit lease bundling hardware, monitoring, and field service, priced against staffing-cost offset, not per-seat or per-feature.
- Tiered by coverage window (overnight-only vs 24/7) and facility capacity (e.g., one unit per 30 residents, echoing the current 1:30 unfilled-shift ratio).
- Uptime SLA holdback: fee reduction if availability falls below threshold, directly addressing the Amazon Astro-style reliability risk flagged in Moat Deep Dive.
- Recurring lease structure builds switching costs over time via accumulating outcomes data, Optimus's weakest current Power (Process Power score of 1), rather than relying on hardware cost alone as the moat.

**Pricing Comparison**

| Alternative | Price | Positioning gap |
|---|---|---|
| ElliQ | $30-60/mo | Reimbursed, no physical monitoring depth |
| Lively PERS | $25-40/mo | Reactive-only |
| Aeolus Aeo / Diligent Moxi | RaaS/lease, undisclosed | Proven facility/hospital deployment, no elder-home precedent |
| Human aide (agency) | $25-35/hr | Owns trust relationship, 40-65% turnover |
| Private overnight aide | >$4,000/mo | Family segment's real anchor price |

At $15K-40K/unit (Future PR range), Optimus prices as a significant premium versus consumer devices and must beat the risk-adjusted cost of the status quo, agency staffing or ElliQ-plus-existing-staff, not just its nominal price, to overcome the DIY threat identified in Competitive Landscape (operators can license Aeolus/Moxi or simply keep hiring). Against the est $15K-30K cost-to-serve above, margins at conservative/base pricing may be thin or negative, a viability risk, not just a positioning choice.

**Scenario Analysis**

Assumes one unit per facility; ARR = price x customer count, pre-cost-to-serve.

| Scenario | Price/unit | 10 customers | 25 customers | 50 customers |
|---|---|---|---|---|
| Conservative | $15K | $150K | $375K | $750K |
| Base case | $25K | $250K | $625K | $1.25M |
| Optimistic | $35K | $350K | $875K | $1.75M |

Even the optimistic case at 50 customers ($1.75M ARR) sits well inside the prior SOM estimate ($5M-20M pilot revenue), and against est cost-to-serve of $15K-30K/unit, conservative and base cases likely run at breakeven or negative gross margin. Whether unit economics work at all, not just which scenario plays out, is the open question (Discovery & Validation Plan, Assumption 1).

**Migration Path**

No existing Optimus elder-care customers or pricing model exists ($0 elder-care revenue per Value Stack), so there is no seat-based base to migrate. The real transition risk is different: founding-customer pilots will likely require subsidized/discounted pricing to secure first logos and outcomes data, then must step up to commercial pricing ($15K-40K) once reimbursement evidence exists. Recommend capping discounted pilot pricing at 12-18 months with a contractual step-up schedule tied to outcomes-data milestones, avoiding an anchor price low enough that the later premium tier triggers churn, a standard SaaS discount-to-list lesson applied here.

**Questions to Improve This Analysis**

1. What is the actual fully-loaded field-service cost per unit (parts, labor, dispatch) at pilot scale?
2. What insurance/liability premium will underwriters quote for humanoid robots present overnight with vulnerable residents?
3. What teleop labor ratio (units per remote operator) is realistic at scale, and does it erode margin?
4. What price will Administrators actually sign in a live paid pilot or LOI, versus stated interview willingness-to-pay?
5. Will Medicare Advantage/HCBS waivers reimburse monitoring-only devices, at what rate, and on what evidence threshold?
6. What is Tesla's internal fully-loaded cost for a home-safe (non-industrial) Optimus variant, distinct from the factory-floor unit?
7. Does discounted pilot pricing change CNA acceptance rates, or is displacement fear price-insensitive?

**Sources**
- [Build vs Buy: Make the Beer Taste Better](https://www.linkedin.com/pulse/build-vs-buy-make-beer-taste-better-sean-o-neill/) - informed DIY-threat framing in pricing defensibility.
- [Hidden Revenue Leaks: Test Your Assumptions](https://www.linkedin.com/pulse/hidden-revenue-leaks-test-your-assumptions-sean-o-neill/) - informed treatment of unvalidated cost/pricing assumptions.
- Prior modules in this thread (Competitive Landscape, Value Stack, Moat Deep Dive, Gap Analysis, Discovery & Validation Plan) - source of all benchmark figures and cost/price estimates carried forward; no new external web research conducted this module.
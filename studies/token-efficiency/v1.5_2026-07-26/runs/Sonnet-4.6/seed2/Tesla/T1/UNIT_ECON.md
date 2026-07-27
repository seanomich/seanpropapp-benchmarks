**Value Creation Analysis** (Physical-Operational framing)

Primary value: displacement of agency labor at $35–55/hr across 4–6 shifts/week per unit. At $45/hr average × 8-hr shift × 5 shifts/week, one Optimus unit replaces est $93,600/year in direct agency spend. Secondary value: elimination of est $4,500–8,000 per CNA vacancy in recruitment and gap-coverage costs. Tertiary: documentation consistency and EHR audit trail.

Total value per unit per year: est $85,000–115,000. At the $100K midpoint, a $8K/month RaaS contract pays back in 12 months - within operator tolerance. Confidence: indicative based on public agency rate data and CMS labor benchmarks. Actual value requires task-completion rate data from live deployment.

**Cost to Serve** (indicative based on public information; flagged assumptions noted)

| Cost Element | Est Monthly/Unit | Assumption |
|---|---|---|
| Hardware amortization (5yr, est $50–100K/unit current) | $833–1,667 | Collapses to $333 at sub-$20K unit cost target |
| Field service + maintenance | $500–1,000 | 8–15% annual unit cost; est from robotics service analogues |
| Remote monitoring + software | $200–400 | Cloud, fleet management, EHR integration |
| Liability insurance | $300–700 | Unvalidated; no carrier has priced robotic care risk |
| Clinical liaison / customer success | $200–400 | Critical for DON confidence; often omitted in robotics models |
| **Total est cost/unit/month** | **$2,033–4,167** | |

At sub-$20K unit cost: est $1,033–2,567/unit/month. Gross margin at commercial pricing ($8–12K/unit/month, scale cost): est 50–70%. Unit cost reduction is a margin driver, not only a sales lever.

**Pricing Mechanic Design**

Recommended: RaaS base fee per unit per month, with an optional performance kicker introduced post-pilot.

Base: $3–5K/unit/month (pilot, subsidized); $8–12K/unit/month (commercial). Performance layer (post-pilot only): 15–20% of audited agency spend reduction above contractual baseline, capped at 1.5× base fee. This aligns Tesla revenue with operator outcomes and creates a co-investment dynamic that CFOs understand.

Term: 24-month minimum preferred. Shorter terms increase churn risk and prevent accumulation of the clinical dataset that is the primary asset being built. Treat subsidized pilot pricing as the cost of data acquisition, not a pricing concession.

**Pricing Comparison**

| Provider | Model | Monthly Cost/Unit | Task Scope |
|---|---|---|---|
| Staffing agency (1 FTE equiv) | Hourly | $5,600–8,800 | Full ADL |
| Diligent/Moxi | RaaS | $5,000–8,000 | Hospital corridor only |
| ElliQ | Subscription | $50–100 | Companion/social only |
| Optimus pilot (target) | RaaS | $3,000–5,000 | Vitals, medication, mobility |
| Optimus commercial (target) | RaaS | $8,000–12,000 | Expanded task suite |

Positioning: penetration at pilot stage; parity-to-premium at commercial stage. Justified by 24/7 availability, zero turnover, and software-upgradeable scope - none of which staffing agencies offer.

**Scenario Analysis** (Year 1 ARR; "customers" = operator chains)

| Scenario | Chains | Sites/Chain | Units/Site | Price/Unit/Mo | Year 1 ARR |
|---|---|---|---|---|---|
| Conservative | 2 | 3 | 5 | $4K | $1.4M |
| Base | 4 | 5 | 8 | $6K | $11.5M |
| Optimistic | 8 | 6 | 10 | $10K | $57.6M |

Conservative: 2-chain supervised pilots at subsidized pricing; regulatory confirmation delays expansion. Base: 4 chains at mixed subsidized/early-commercial pricing following positive 90-day pilot data. Optimistic: 8 chains scaling post-pilot, early-commercial pricing; requires insurance structure confirmed and regulatory pathway named by month 6. A 50-chain Year 1 is not modeled - the 24–48 month regulatory and clinical evidence timeline established in prior modules makes this implausible before 2029.

**Migration Path**

No existing customer base; Optimus has zero commercial care deployments. The migration risk runs in the opposite direction: pilot contracts at $3–5K/unit/month must step up to $8–12K/unit/month without triggering churn.

Mitigation: build commercial pricing triggers directly into the pilot MSA - "pricing steps to $X upon regulatory clearance confirmed and 95% uptime sustained over 90 days." Operators see the commercial price before signing. They are not ambushed by it at renewal. This also communicates confidence in the product trajectory, which PE CFOs read as a positive signal.

**Questions to Improve This Analysis**

1. What is the current fully-loaded production cost per unit, including materials, labor, and Gigafactory overhead? The public estimate of $50–100K determines whether pilot-stage RaaS is margin-negative and by how much.
2. At what production volume does Tesla reach sub-$20K unit cost, and what is the realistic timeline to that volume? This sets the commercial pricing unlock date.
3. Have CNA Healthcare, Zurich Healthcare, or Coverys been approached for coverage pricing? Their willingness and rate floor is a hard constraint on the RaaS pricing minimum - not a negotiating detail.
4. What is the maintenance failure rate and mean-time-to-repair in current Gigafactory deployments? Field service cost is the largest cost-to-serve variable and is entirely an assumption here.
5. What task completion success rate does Optimus achieve in unstructured environments comparable to assisted living common areas? The $85–115K/unit/year value estimate is entirely dependent on actual hours substituted.
6. Do operator GCs require a minimum liability coverage limit as a condition of contract execution? If yes, this sets the insurance cost floor before a single unit ships.
7. What is the buyer's willingness-to-pay ceiling before procurement escalates to board approval, and what evidence package (pilot data, peer comparison, insurance confirmation) unlocks sign-off at $10K+/unit/month?

---

**Sources**

- [CMS National Health Expenditure Data](https://www.cms.gov/research-statistics-data-and-systems/statistics-trends-and-reports/nationalhealthexpenddata) - US elder care and nursing facility labor spend benchmarks
- [Diligent Robotics](https://diligentrobots.com) - Moxi RaaS pricing directional reference (marketing content; treat as indicative, not audited)
- [Bureau of Labor Statistics Occupational Employment Statistics - Healthcare Support](https://www.bls.gov/oes/current/oes_nat.htm) - CNA base wage benchmarks
- [PHI National - Direct Care Workforce](https://phinational.org) - CNA turnover rates and vacancy cost estimates
- Hidden Revenue Leaks - Testing assumptions and pricing floor validation methodology: https://www.linkedin.com/pulse/hidden-revenue-leaks-test-your-assumptions-sean-o-neill/
- Leaders Must Walk the Value Chain - Cost-to-serve direct observation framework: https://www.linkedin.com/pulse/leaders-must-walk-value-chain-sean-o-neill/
**Value Creation Analysis**

The highest-value activity Optimus performs is shift gap coverage on nights and weekends - the most expensive and hardest-to-fill staffing need. Prior modules established that unfilled shifts cost est $600-1,200 in agency premiums per event. A 100-resident ALF with a 15% vacancy rate generates est 40-60 uncovered aide hours per week. Five Optimus units covering eight hours each per day eliminate est $1.4M-2.1M in annual agency spend at the top of that range. CMS civil monetary penalty avoidance adds a second value stream: penalties up to $100,000 per survey cycle create financial urgency that converts COO interest into CFO-co-signed budget authority.

**Cost to Serve**

Indicative based on public information. All figures require internal validation.

| Cost Element | Est Monthly per Unit | Assumption |
|---|---|---|
| Hardware amortization (est $25K, 5-year life) | $417 | Unit cost unvalidated; $25K used as conservative near-term figure |
| Maintenance and parts | $150-$250 | Assumed 7-10% of unit cost annually; care-setting wear profile unknown |
| Remote monitoring and fleet software | $200-$400 | No confirmed Optimus fleet platform exists |
| Clinical support and success management | $300-$600 | Amortized across 10-20 unit cohort; scales down with density |
| Liability insurance premium | $200-$500 | First-of-kind underwriting; highly uncertain until insurer quotes |
| Data connectivity and compute | $100-$200 | Estimated from cloud and connectivity benchmarks |
| **Total estimated cost to serve** | **est $1,370-$1,967** | Before sales, G&A, and R&D allocation |

At $4,000/month RaaS, gross margin lands at est 50-65% per unit at steady state. This collapses if hardware cost exceeds $25K or insurer premiums price materially above $500/month.

**Pricing Mechanic Design**

RaaS monthly subscription per unit, classified as operating expense. Volume tiers for multi-site operators. Pricing anchored to "below agency staffing breakeven" established in prior modules.

- Base: est $3,500-$4,500/unit/month for single-facility deployments (1-10 units)
- Volume: est $2,800-$3,500/unit/month for REIT operators (50+ units across portfolio)
- Outcome share (optional): base at est $3,000 plus 20-25% of documented agency spend reduction, audited via EHR cost logs

The outcome-share variant is the most defensible against competitor and DIY threats: it monetizes what Optimus actually delivers rather than what it costs to produce.

**Pricing Comparison**

| Alternative | Monthly Cost per Shift Equivalent | Structure |
|---|---|---|
| Agency staffing (1 FTE equivalent) | est $13,000-$26,000 | Variable; per-shift booking |
| Employed CNA (fully loaded) | est $3,300-$4,200 | Fixed; excludes turnover cost |
| Diligent Robotics Moxi (wheeled) | est $8,000-$12,000 | RaaS; hospital only; no ADL capability |
| ElliQ companion tablet | est $125-$175 | SaaS; no physical capability |
| **Optimus (proposed)** | **est $3,500-$4,500** | RaaS; dexterous ADL; below CNA fully-loaded cost |

Positioning: penetration relative to agency staffing, parity-to-premium relative to an employed CNA, significantly below Moxi. No competitor offers dexterous physical care at this price point.

**Scenario Analysis**

| Scenario | Facilities | Avg Units | Monthly Rate | Year 1 ARR |
|---|---|---|---|---|
| Conservative | 10 | 3 | $3,500 | est $1.3M |
| Base Case | 25 | 5 | $4,000 | est $6.0M |
| Optimistic | 50 | 8 | $4,500 | est $21.6M |

Year 1 ARR in all three scenarios is a validation signal, not a profitability milestone. The optimistic scenario requires 50 signed facility contracts within 12 months of first commercial deployment - implausible given 90-day pilot protocols and the insurer underwriting prerequisite. Treat Year 1 as signal generation only.

**Migration Path**

Tesla has no existing external customers to migrate. The transition challenge belongs to the buyer: moving from agency staffing contracts to Optimus RaaS without coverage gaps. Recommended structure: parallel deployment for the first 90 days, with Optimus units running alongside existing staffing contracts. Agency contracts reduce as pilot reliability data accumulates. A 6-month parallel run prevents clinical risk and gives the Director of Nursing evidence before full commitment. Contract minimum: 12-month RaaS term with a coverage guarantee clause specifying Tesla's response time for offline units - mimicking the reliability SLA operators currently expect from agencies.

**Questions to Improve This Analysis**

1. What is the manufacturing cost per unit at 50, 200, and 1,000 units? The entire pricing model collapses if the est $25K assumption is wrong.
2. What professional indemnity premium will a first-mover insurer quote for a supervised 10-unit pilot? This is the most uncertain cost element and the commercial gate for any first contract.
3. What agency cost reduction do ALF operators actually document in facility P&Ls versus their stated exposure in interviews? The SAY/DO gap here could materially shift willingness-to-pay.
4. What is the fully-loaded cost per Moxi unit at active Diligent Robotics customer facilities? This is the most credible RaaS pricing benchmark available.
5. Does PointClickCare or Epic charge a per-event API fee for robot-generated care data ingestion? This directly affects the data connectivity cost estimate.
6. What is the average facility tenure before an ALF operator switches care technology vendors? LTV cannot be modeled without a churn proxy from adjacent care tech.
7. At what unit density per facility does the clinical support and fleet management cost per unit begin to drop materially? Density economics determine whether REIT portfolio channels create meaningfully better margins than single-facility deployments.

**Sources**

- [Leaders Must Walk the Value Chain](https://www.linkedin.com/pulse/leaders-must-walk-value-chain-sean-o-neill/) - cost-to-serve and operational metrics framing
- [Diligent Robotics](https://diligentrobots.com) - Moxi RaaS pricing benchmark
- [Intuition Robotics ElliQ](https://elliq.com) - companion tablet pricing (public sources; directional)
- [BLS Occupational Employment Statistics](https://www.bls.gov/oes/current/oes311120.htm) - CNA wage and fully-loaded cost data
- Prior module outputs: Competitive Landscape (agency staffing cost data, Moxi benchmark), JTBD (CMS penalty context), Gap Analysis (insurer underwriting as v1 gate), Value Stack (gross margin dependency on unit cost)
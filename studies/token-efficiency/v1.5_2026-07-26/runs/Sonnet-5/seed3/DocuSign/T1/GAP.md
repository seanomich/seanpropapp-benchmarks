**Gap Executive Summary**

The Future Press Release describes a shipped, trusted AI negotiation layer generating six-figure customer savings, a defensible cross-customer benchmark moat, and validated cross-sell attach; DocuSign today has no negotiation product, no negotiation-specific API, and zero pilot or usage data; only Navigator (repository/insights) and Maestro (workflow orchestration) exist. The gap is severe: nearly every customer-facing claim in the release is unvalidated hypothesis, not roadmap commitment. Critical path runs through three tests, framed via IDEO's Desirability/Feasibility/Viability lens: whether GCs will tolerate AI-in-the-loop flagging (Desirability), whether a negotiation API can ship in 12-18 months (Feasibility), and whether cross-sell attach beats typical single-digit CLM attach rates (Viability). Until those three resolve, the $60-100M SOM is a call option, not committed pipeline.

**Minimum Sellable Product (MSP)**

The minimum version a Commercial Contract Manager would pay a subscription uplift for: AI clause risk-flagging benchmarked against the customer's own historical signed contracts already resident in Navigator (not pooled cross-customer data); redline suggestions surfaced inside the existing negotiate-sign-store flow; an audit trail linking each flagged risk to the final executed clause; delivered as a tier upgrade on the existing DocuSign subscription, avoiding a new procurement cycle. Out of scope: pooled/cross-customer benchmark data (the "1B+ signed agreements" moat claim conflicts with the no-cross-customer-sharing governance decision), counterparty-facing negotiation features, a GC/Enterprise Legal Ops tier, a negotiation-specific public API, and outcome-based pricing.

**Effort and Risk for Critical Gaps**

*Own-contract benchmark engine (Feasibility)*: Size M. Risk: many customers may lack sufficient contract volume for statistically meaningful benchmarking. If not closed: ship a rule-based clause library instead; less differentiated, still sellable.

*GC trust in AI flagging (Desirability)*: Size L, an adoption/change-management problem, not just a product one. Risk: one "AI-approved bad clause" incident could damage trust platform-wide. If not closed: skip the GC/Enterprise Legal Ops tier for v1 and stay on the Contract Manager beachhead; still a credible launch.

*Negotiation-specific API (Feasibility)*: Size M/L. Risk: blocks the Integration Engineer persona and SI ecosystem entirely. If not closed: v1 ships UI-only, which is acceptable for the beachhead but caps expansion into Enterprise Legal Ops.

*Cross-sell attach validation (Viability)*: Size S, a research task, not a build task. Risk: if attach doesn't clear single-digit CLM norms, the SOM narrative collapses. Doesn't block a bounded pilot, but must resolve before scaling capital.

**What Can We Cut from v1? What's Non-Negotiable?**

*Non-Negotiable for v1*: in-flow risk-flagging at the negotiate stage; the flag-to-executed-clause audit trail; subscription-tier packaging (not a new standalone tool); Contract Manager beachhead focus.

*Cut from v1*: cross-customer benchmark data/moat; GC/Enterprise Legal Ops tier; negotiation API and SI ecosystem; outcome-based/leakage pricing; counterparty-facing negotiation features.

*Gray zone*: minimum viable contract-volume threshold for benchmarking to be credible per customer; whether to soft-launch to a small GC cohort for feedback without full liability guardrails in place, versus withholding entirely until Desirability testing completes.

**Gap Analysis Table**

| Press Release Claim | Current Reality | Gap Severity | Action Required |
|---|---|---|---|
| AI negotiation workspace live, standard tier by 2028 | No shipped negotiation product; only Navigator/Maestro exist | Critical | Build |
| Benchmarks vs. customer's own signed-contract history | No negotiation-specific benchmarking capability built | Critical | Build |
| GCs trust AI flagging, cite risk-reduction outcomes | GC interest is SAY-heavy (interviews), zero DO (usage) evidence | Critical | Partner/Build (pilot) |
| Documented API for negotiation-stage data (Integration Engineer) | No confirmed negotiation-specific API exists | Major | Build |
| Cross-sell attach drives $60-100M SOM | No signed pilot or attach data; industry CLM attach historically low single digits | Major | Buy (research/validation) |

**Sources**
- IDEO Desirability/Feasibility/Viability framework: https://designthinking.ideo.com
- Prior modules (Future Press Release, Discovery & Validation Plan, Competitive Landscape, Positioning Statement) for claim baseline and validated-vs-hypothesis distinctions.
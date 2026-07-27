**Gap Executive Summary**
The June 2028 vision (>4,000 enterprises, agent-callable cross-customer benchmarks, true counterparty negotiation, ~30% lower outside-counsel spend) is a large stretch from today's reality: DocuSign ships e-signature plus a young IAM platform with Navigator as a contract repository, no proven negotiation UX, no statistically validated cross-customer clause benchmarks, and no consent-cleared aggregation pipeline. The gap is Major-to-Critical, concentrated in three places: benchmark data density/credibility, consent/antitrust-safe aggregation, and lawyer-grade redline UX. The critical path runs benchmark validation, then consent pipeline, then UX, in that order, because nothing else is sellable if the benchmark is not trusted.

**Minimum Sellable Product (MSP)**
The minimum a GC or CPO would actually pay for: an internal, pre-signature review-assist inside DocuSign IAM that, on a defined set of standard high-volume agreements (NDAs, MSAs, common procurement paper), flags clauses that are off-market against a Navigator-derived benchmark and recommends a counter position, with a visible confidence/sample-size indicator per clause. In scope: benchmark flagging plus counter on standard agreements; clause-level confidence display; consent-based aggregation live for at least the pilot cohort; usage-priced add-on billing inside IAM budget. Out of scope for MSP: true counterparty-facing redline exchange; full agent-callable negotiation API; coverage of bespoke/long-tail clauses and non-English contracts; Word-native drafting-speed parity. The MSP sells the one falsifiable promise (off-market detection plus a number), not the full intelligence-layer narrative.

**Effort and Risk for Critical Gaps**

**Benchmark data density and per-clause credibility (XL).** Risk: thin samples produce a wrong recommendation; one bad call erodes trust irreversibly (Discovery Assumption 2). If not closed, there is no credible v1; this is the gating gap.

**Consent-based, antitrust-safe aggregation pipeline (L).** Risk: customers refuse opt-in, or counsel deems cross-customer use indefensible (especially GDPR/Western Europe). If not closed, cannot legally use the data that is the entire moat; cannot launch.

**Lawyer-grade redline / negotiation UX (L).** Risk: win the exec sale, lose the daily user, churn after one renewal (the shelfware risk from JTBD). If not closed, can still launch a narrower review-assist v1 for Deal Desk/procurement, but enterprise legal adoption suffers.

**Agent-callable negotiation APIs (M).** Risk: UI-only reduces DocuSign to signing utility as Harvey/Ironclad become the negotiation brain. If not closed, v1 is still credible; this is a 12-24 month fast-follow, not a launch blocker.

**True counterparty-facing redline exchange (XL).** Risk: highest-value, hardest, unproven. If not closed, v1 remains credible as internal leverage tooling; defer to v2/v3.

**Non-Negotiable for v1**
- Off-market flagging plus recommended counter on standard agreements, with per-clause confidence/sample-size shown.
- Consent and antitrust clearance for the pilot data set (no shortcut; the moat is illegal without it).
- Usage-priced add-on billing live inside IAM budget.
Without these the MSP is not credible and buyers will not pay.

**Cut from v1 (defer to v2/v3)**
- True counterparty-facing redline exchange.
- Full vertical/clause breadth and non-English coverage.
- Word-native drafting-speed parity (compete on benchmarking, not keystrokes).

**Gray zone (flag for decision)**
- Agent-callable APIs: strategically urgent per JTBD/Competitive modules, but arguably a fast-follow rather than launch gate. Team must decide whether to ship a minimal authenticated endpoint in v1 to plant the flag versus wait. Recommend a minimal read-only benchmark endpoint in v1.
- Depth of UX: how far past "good enough review-assist" to invest before the benchmark is proven.

Apply IDEO's Desirability/Feasibility/Viability lens to the internal FAQ on this scope: Desirability hinges on GC/CPO valuing benchmarking over drafting speed (unvalidated, Assumption 1). Feasibility hinges on benchmark density and the consent pipeline (the two XL/L gating gaps). Viability hinges on attach-rate conversion in the IAM base and acceptance of usage pricing without re-procurement. The MSP deliberately narrows scope to the smallest slice where all three can be evidenced in a contained pilot before platform-scale capital.

**Gap Analysis Table**

| Press Release Claim | Current Reality | Gap Severity | Action Required |
|---|---|---|---|
| Cross-customer benchmarks from >1.6M orgs flag off-market terms | Navigator is a repository; no validated per-clause/vertical benchmark, density unproven | Critical | Build |
| Customers consent to anonymized aggregation; data never leaves platform | No consent pipeline or antitrust-cleared model; GDPR untested | Critical | Build |
| Recommends counter number/language pre-signature | No proven negotiation/redline UX; competitors lead | Major | Build/Buy |
| Same intelligence exposed to negotiation agents via APIs | Agent-grade endpoints nascent/UI-only | Major | Build |
| ~30% lower outside-counsel spend; weeks to hours | Illustrative, unvalidated; no pilot evidence | Major | Validate (pilot) |

Sources
- [IDEO Desirability/Feasibility/Viability](https://designthinking.ideo.com) - framing the internal FAQ scope test
- [Amazon Working Backwards](https://www.aboutamazon.com/news/workplace/working-backwards) - press-release-vs-reality gap method
- [Build vs Buy (O'Neill)](https://www.linkedin.com/pulse/build-vs-buy-make-beer-taste-better-sean-o-neill/) - acquire AI-native drafting UX rather than build
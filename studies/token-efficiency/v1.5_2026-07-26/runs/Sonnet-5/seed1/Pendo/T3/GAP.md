**Gap Executive Summary**

The gap between the 2028 press release vision and Pendo's current state is major, not fundamental. The core deliverable, a unified flag-to-outcome data model, does not exist today; every quantified claim (30-day reporting, 1-quarter governance workflow, $150-250M ARR) assumes execution speed and cross-org trust that are unproven. The critical path is two parallel tracks: build the reporting layer, and prove to VP Engineering/Release Engineering that LaunchDarkly's API and SLA won't degrade. If either slips, the cross-sell thesis stalls, but the underlying assets already exist in both products, so this is integration and productization risk, not invention risk.

**Minimum Sellable Product (MSP)**

In: read-only cross-product reporting linking LaunchDarkly flag-exposure cohorts to Pendo adoption, usage, and sentiment data, scoped to accounts already running both products; SSO/account linking; exportable dashboard answering "what happened to this metric after this flag shipped"; LaunchDarkly's core product, API, and pricing untouched and separately supported.
Out: automated scale/kill governance workflow, revenue-attribution modeling, AI Configs/LLM rollout governance, unified or repriced bundle. A customer should be able to pay for the MSP alone and retire or scale one feature decision within weeks using it; that is the credibility bar, not a fuller platform story.

**Effort and Risk for Critical Gaps**

*Unified flag-to-outcome data model (native reporting)* - Effort: L. Risk: LaunchDarkly's event schema and Pendo's analytics model may not reconcile cleanly inside 1-2 quarters (a desirability gap: without it, there's nothing to prove). If not closed, a narrower version (manual export/CSV join) can still ship, but the "prove it in weeks" claim is lost.

*API/SLA independence guarantee for VP Eng/Release Eng* - Effort: S/M (contractual and organizational, not technical). Risk: this is the single largest viability threat already flagged in JTBD: if engineering doesn't believe it, churn to Statsig or Harness/Split can happen before reporting even ships. This cannot be skipped; without it, no credible v1 launch is possible.

*Automated scale/kill governance workflow* - Effort: XL. Risk: requires new cross-org decision process design (a feasibility question), unproven with any customer. If not closed, the MSP still launches as read-only reporting; this defers cleanly to v2.

*Cross-sell account/budget overlap validation* - Effort: S (diligence, not build). Risk: if real overlap is lower than assumed, the entire ARR case shrinks (both a desirability and viability question). MSP can still ship without this resolved, but GTM scaling should not proceed until it is.

**What Can We Cut? What's Non-Negotiable?**

Non-Negotiable for v1: working read-only flag-to-outcome reporting; an explicit, pre-close, contractual LaunchDarkly API/SLA independence commitment; at least one credible pilot showing a feature retired or scaled within weeks.
Cut from v1: automated governance workflow, revenue-attribution/ROI modeling, AI Configs integration, any bundled or repriced packaging.
Gray zone: whether the reporting rollout is self-serve or white-glove; whether security/procurement review (SOC2, data residency) is in MSP scope now or added at v2; how soon to market to VP Engineering before trust is demonstrably earned, since premature framing could harden resistance rather than reduce it.

**Gap Analysis Table**

| Press Release Claim | Current Reality | Gap Severity | Action Required |
|---|---|---|---|
| Cross-product reporting live within 30 days of opt-in | No unified data model; flag and adoption data live in separate schemas | Critical | Build |
| Full governance (scale/kill) workflow live within 1 quarter | No workflow designed; concept only | Critical | Build |
| LaunchDarkly API/SLA unchanged, no forced migration | True pre-close; untested under post-close consolidation pressure | Major | Partner (contractual) |
| $150-250M incremental ARR in 24 months | No verified account overlap or budget-holder mapping | Major | Buy/verify (diligence) |
| Premium add-on pricing accepted by customers | No pricing test conducted | Minor-Major | Build (pricing test) |

**Sources**
- IDEO Desirability/Feasibility/Viability: https://designthinking.ideo.com - used to tag each critical gap by which dimension it threatens (desirability, feasibility, viability) rather than treating all gaps as pure build effort.
- Amazon Working Backwards: https://www.aboutamazon.com/news/workplace/working-backwards - framework underlying the press-release-to-reality comparison.
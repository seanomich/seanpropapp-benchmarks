**Gap Executive Summary**

The gap between the June 2028 press release and Optimus today is severe and overwhelmingly non-technical. The press release sells a certified, insured, non-teleoperated fleet performing hands-on contact tasks (lifts, repositioning) billed per care-hour below agency rate; Optimus today is a pre-production, heavily teleoperated general-purpose prototype with zero clinical evidence, no safety certification, no reimbursement code, and no care-orchestration software. Hardware and manufacturing scale (Tesla's real edge) are the smallest part of the gap; the critical path runs through autonomous human-contact safety, regulatory clearance, liability underwriting, and EHR/nurse-call integration. None of these are closeable in under 24-36 months, which means the press release date is the assumption most at risk, not the feature set.

**Minimum Sellable Product (MSP)**

The minimum a labor-short assisted-living operator would actually pay for is a supervised, single-task or narrow-task fleet that displaces a calculable agency-labor line. Concretely, in scope: one or two structured, non-ambulatory-risk tasks (e.g., supervised repositioning assist or scheduled supply/meal transport within a wing), human-on-site supervision retained, an immutable audit log per action, a defined liability-transfer contract for the certified task only, basic nurse-call and scheduling integration, and RaaS metered billing benchmarked below the local agency aide rate. Out of scope for MSP: unsupervised operation, full ambulation/fall-catch, free-form household tasks, home deployment, companionship, payer reimbursement (operator pays directly from labor budget). The MSP wins because the COO can defend a dollars-per-care-hour number and the Director of Nursing accepts a bounded, insured, supervised task, the two vetoes identified in ICP and JTBD. Revenue comes from operator labor budgets, not payer codes, so the MSP does not wait on reimbursement.

**Effort and Risk for Critical Gaps**

**Non-teleoperated autonomy for contact tasks (XL).** Risk: FSD-to-manipulation transfer may not generalize to unstructured human-contact safety; this is the binding feasibility constraint. If unclosed, there is no credible v1, only a teleoperation service (1X's model, with its privacy and scaling liabilities). This gap cannot be cut.

**Safety certification + liability underwriting (XL).** Risk: 2-4 year regulatory slog across TÜV/UL and per-market regimes; no precedent for insured human-contact robots. If unclosed, no DoN sign-off and no liability transfer, so the MSP collapses to an uninsured tool nobody will deploy at the bedside. Partial path: certify one narrow task first.

**Care-orchestration software / EHR-nurse-call integration (L).** Risk: closed-appliance approach strands deployment at single-site pilots. If unclosed, you can still launch a single-wing v1, but you forfeit the fleet-scale moat and multi-site expansion. Build or partner.

**Audited at-scale unit cost below agency labor (M).** Risk: supervision overhead erases the cost advantage. If unclosed, the ROI pitch fails; but Tesla's manufacturing curve makes this the most likely gap to close.

**What Can We Cut from v1? What's Non-Negotiable?**

**Non-Negotiable for v1:** bounded autonomous execution of at least one contact-adjacent task with human supervision; certification (even narrow/single-task) for that task; liability-transfer contract; auditable action log; cost-per-care-hour below the operator's agency rate; nurse-call/scheduling integration.

**Cut from v1:** payer reimbursement coding (Japan LTCI, German Pflege, US Medicaid); home/adult-child deployment; companionship and emotional-support features; full ambulation and unsupervised fall response; multi-task generality; the global "care utility" framing. All belong to v2/v3 and a later module would only dilute v1 focus.

**Gray zone (flag for discussion):** degree of supervision required (1:1 vs 1:many drives the entire unit-economics case); whether to lead with a lower-safety-bar beachhead (post-discharge transition units, disability/veteran programs) instead of eldercare to clear certification faster; build vs partner for the orchestration software; whether to acquire a clinical/regulatory team rather than build it.

**Gap Analysis Table**

| Press Release Claim | Current Reality | Gap Severity | Action Required |
|---|---|---|---|
| Non-teleoperated hands-on care tasks | Pre-production, heavily teleoperated demos | Critical | Build |
| Cleared safety certification, liability transfers to fleet | No certification, no underwriter, no clinical evidence | Critical | Build + Partner (insurer, notified body) |
| Open care-orchestration API (nurse-call, EHR, scheduling) | No care software; closed appliance | Major | Build or Buy |
| Per-care-hour cost below agency rate, audited | Unproven at scale; supervision overhead unmodeled | Major | Build (Tesla cost curve) |
| Payer-reimbursed RaaS (LTCI, Pflege, Medicaid) | No reimbursement code anywhere | Major (cut from v1) | Partner (payers) |

Sources
- [Figure AI](https://www.figure.ai) - humanoid feasibility benchmark, industrial focus
- [1X Technologies](https://www.1x.tech) - teleoperation-dependent home model as feasibility contrast
- IDEO Desirability/Feasibility/Viability: https://designthinking.ideo.com - gray-zone and MSP feasibility framing
- Build vs Buy (S. O'Neill): https://www.linkedin.com/pulse/build-vs-buy-make-beer-taste-better-sean-o-neill/ - orchestration build/buy/partner decision
# DIGEST: Gap Analysis

**Verdict**
- Gap: moderate in infrastructure, severe in proof. Workspace = extension, not greenfield.
- Critical path is NOT engineering. Two bets: (1) AI redlining clears trust/liability bar on customers' OWN historical contracts; (2) installed base converts at SOM rates.
- Until evidenced with design partners, $80–180M ARR is an unfunded hypothesis.

**MSP** (mid-market legal-ops/procurement, pays $25K–$100K)
1. AI redlining trained on customer's own signed contract history (not generic benchmarks)
2. Rules-based auto-clear of low-risk terms, user-set thresholds
3. Human-in-loop approval routing for exceptions
4. Full audit trail in existing DocuSign repository
5. Native operation inside IAM
- In scope: standard high-volume agreements (NDAs, sales, standard procurement).

**Effort/Risk (critical gaps)**
- Accuracy on customer's own contracts — Effort L. THE trust gate; THE product. No v1 without it.
- Human-in-loop approval + audit in repo — Effort M. Differentiator vs standalone redliners.
- Auto-clear rules engine — Effort M. Constrained conservative v1 can ship.
- Installed-base conversion / IAM add-on packaging — Effort S–M (commercial, not eng). Underwrite SOM only after pilot conversion data.
- Agent-readable APIs + cross-customer data network — Effort XL. v2/v3 moat (2–3 yr), NOT v1.

**v1 Non-Negotiable:** own-history redlining; human-in-loop; audit trail in repo; native IAM.
**Cut to v2/v3:** agent APIs; cross-customer clause network; counterparty-facing negotiation; complex enterprise agreements; non-English/multi-region; autonomous handling.
**Gray zone:** auto-clear rules breadth; RevOps/CRM-triggered auto-clear v1-vs-v2; procurement clause-library depth; EU data-residency posture.

**Gap table severity**
- Critical: own-history redlining (Build/validate); 70% cycle-time, 9d→<2d (Validate, illustrative not measured); installed-base SOM conversion — NDR high-single-digit (Validate, paid pilots).
- Major: auto-clear (Build); human-in-loop audit (Build/extend).
- Major-deferrable: agent APIs/data network (v2/v3).

**Framing:** IDEO D/F/V — accuracy + lawyer adoption = Desirability/Feasibility (design partners); installed-base WTP = Viability (signed paid pilots only).
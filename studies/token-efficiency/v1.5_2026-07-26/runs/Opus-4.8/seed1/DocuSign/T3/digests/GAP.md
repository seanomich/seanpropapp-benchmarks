**DIGEST — Gap Analysis**

**Vision (June 2028):** >4,000 enterprises; agent-callable cross-customer benchmarks; true counterparty negotiation; ~30% lower outside-counsel spend.

**Overall gap:** Major-to-Critical. Three concentration points: benchmark data density/credibility; consent/antitrust-safe aggregation; lawyer-grade redline UX.
**Critical path (ordered):** benchmark validation → consent pipeline → UX. Rationale: nothing sellable if benchmark not trusted.

**MSP:** Internal, pre-signature review-assist inside DocuSign IAM. On standard high-volume agreements (NDAs, MSAs, common procurement paper): flags off-market clauses vs Navigator-derived benchmark + recommends counter, with per-clause confidence/sample-size indicator.
- In scope: benchmark flag+counter (standard agreements); clause-level confidence; consent-based aggregation live for pilot cohort; usage-priced add-on billing inside IAM budget.
- Out of MSP: counterparty-facing redline exchange; full agent-callable negotiation API; bespoke/long-tail + non-English; Word-native drafting-speed parity.

**Gap effort/risk:**
- Benchmark density/per-clause credibility — **XL**, gating; thin samples = irreversible trust loss (Discovery Assumption 2).
- Consent/antitrust-safe aggregation — **L**; refusal/indefensibility (GDPR/W.Europe) = cannot launch.
- Lawyer-grade redline UX — **L**; shelfware/churn risk; narrower v1 possible.
- Agent-callable negotiation APIs — **M**; 12–24mo fast-follow, not launch blocker.
- Counterparty-facing redline exchange — **XL**; defer v2/v3.

**Non-negotiable v1:** off-market flag+counter w/ per-clause confidence; consent+antitrust clearance for pilot data; usage-priced add-on billing in IAM budget.
**Cut to v2/v3:** counterparty redline exchange; full clause/vertical breadth + non-English; Word drafting-speed parity.

**DECISIONS:** Recommend minimal read-only benchmark endpoint in v1 (plant flag). UX depth = gray zone. Build-vs-Buy: acquire AI-native drafting UX, don't build.

**DFV (IDEO):** Desirability=GC/CPO valuing benchmarking>drafting (Assumption 1, unvalidated); Feasibility=benchmark density + consent (XL/L gates); Viability=IAM attach-rate + usage-pricing acceptance w/o re-procurement.

**Gap table verdicts:** benchmarks=Critical/Build; consent=Critical/Build; counter recommendation=Major/Build-Buy; agent APIs=Major/Build; ~30%/weeks-to-hours=Major/Validate(pilot).

*(~255 words)*
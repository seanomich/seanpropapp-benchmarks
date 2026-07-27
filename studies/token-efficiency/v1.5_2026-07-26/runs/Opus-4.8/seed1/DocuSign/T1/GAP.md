**Gap Executive Summary**
The gap between the press release vision and DocuSign's reality today is moderate in infrastructure but severe in proof. DocuSign already owns the hard-to-replicate assets the vision rests on (signature-to-repository system of record, IAM with Navigator and Maestro, Lexion-derived AI), so the workspace is an extension, not a greenfield build. The critical path is not engineering: it is validating that AI redlining clears the trust and liability bar on customers' own historical contracts, and that the installed base converts at SOM rates. Until those two bets are evidenced with design partners, the $80–180M ARR story is an unfunded hypothesis.

**Minimum Sellable Product (MSP)**
The minimum a mid-market legal-ops or procurement buyer would actually pay $25K–$100K for: (1) AI redlining that ingests and trains on a sample of the customer's own signed contract history, then suggests redlines and flags high-risk clauses against that history (not generic benchmarks); (2) rules-based auto-clear of low-risk standard terms with user-set thresholds; (3) human-in-the-loop approval routing for exceptions; (4) full audit trail of every AI suggestion, override, and decision, inside the existing DocuSign repository; (5) native operation inside IAM (no new tool, no rip-and-replace). In scope: standard, high-volume agreements (NDAs, sales contracts, standard procurement). Out of scope for MSP: bespoke/complex enterprise agreements, counterparty-facing negotiation, agent-readable APIs, cross-customer clause data network, non-English contracts, and autonomous signing. The MSP sells cycle-time compression on standard agreements with lawyer trust intact — nothing more.

**Effort and Risk for Critical Gaps**

**Accuracy on customer's own contracts (the trust gate).** Effort: L. Lexion gives a head start, but tuning to per-customer history and clearing a lawyer's sign-off bar is the hard part. Risk: if accuracy misses, the adoption gate (Contract Manager) refuses to use it and the proposition collapses. Without closing this, there is no credible v1 — this is the product.

**Human-in-loop approval + audit inside repository.** Effort: M. Builds on existing audit and workflow primitives. Risk: weak controls trigger liability objections from GC. Cannot launch without it; it is the differentiator versus standalone redliners.

**Auto-clear rules engine for low-risk clauses.** Effort: M. Risk: over-aggressive auto-clear creates liability exposure; too conservative and the 70% cycle-time claim evaporates. A constrained v1 can ship with narrow, conservative rules.

**Installed-base conversion / packaging as IAM add-on.** Effort: S–M (commercial and packaging, not engineering). Risk: attach rates below SOM assumptions sink the ARR thesis. Launchable, but underwrite SOM only after pilot conversion data.

**Agent-readable negotiation APIs + cross-customer data network.** Effort: XL. Risk: absence forecloses the upmarket and "neutral rail" thesis, ceding the layer to Spellbook/Sirion/counterparty agents. We CAN launch a credible v1 without it — it is a 2–3 year moat play, not a v1 requirement.

**What Can We Cut from v1? What's Non-Negotiable?**

**Non-Negotiable for v1:** redlining trained on the customer's own contract history; human-in-the-loop approval; full audit trail in the repository; native operation inside IAM. Without these the MSP is just another commoditizable Word-plugin redliner and customers default to the cheaper alternative.

**Cut from v1 (defer to v2/v3):** agent-readable negotiation APIs; cross-customer clause-and-outcome data network; counterparty-facing negotiation; enterprise-legal complex agreements; non-English/multi-region model isolation beyond launch geos; full autonomous handling.

**Gray zone (team judgment, flag for discussion):** breadth of the auto-clear rules engine at launch (liability versus cycle-time tradeoff); whether to include RevOps/CRM-triggered sales-contract auto-clear in v1 or v2; depth of buy-side procurement clause libraries; data-residency posture required to close Western European design partners. Per IDEO Desirability/Feasibility/Viability: accuracy and lawyer adoption are Desirability/Feasibility risks resolved with design partners; installed-base WTP is the Viability risk resolved only by signed paid pilots.

**Gap Analysis Table**

| Press Release Claim | Current Reality | Severity | Action |
|---|---|---|---|
| AI suggests redlines trained on customer's own signed history | Lexion AI intelligence exists; per-customer accuracy unproven and unvalidated | Critical | Build (validate w/ design partners) |
| Auto-clears low-risk clauses within user-set rules | No rules-based negotiation auto-clear shipped | Major | Build |
| Human-in-loop + full audit inside repository | Audit/repository (Navigator) exists; negotiation-decision logging not productized | Major | Build (extend) |
| 70% cycle-time cut, 9 days to under 2 | Illustrative, not measured on live deployments | Critical | Validate (baseline vs post-deploy) |
| Agent-readable APIs / cross-customer data network | Not built; roadmap only | Major (deferrable) | Build (v2/v3) |
| Converts installed base at SOM rates | NDR high-single-digit; attach rates unverified | Critical | Validate (paid pilots) |

Sources:
- [IDEO Desirability/Feasibility/Viability](https://designthinking.ideo.com) - framing of gray-zone risks for the internal FAQ.
- Prior modules (Future Press Release, Discovery & Validation Plan, Competitive Landscape) - vision claims, trust gate, and ARR thesis.
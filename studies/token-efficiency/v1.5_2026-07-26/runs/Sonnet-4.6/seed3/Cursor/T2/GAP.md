**Gap Executive Summary**

The press release vision requires Cursor to close three structural gaps simultaneously by 2028: enterprise compliance depth sufficient to clear Fortune 500 procurement, Composer reliability sufficient for supervised then unsupervised production use, and a top-down sales motion capable of converting PLG traction into $100K+ contracts. Each gap is independently material; together they represent 18-30 months of disciplined execution. The critical path runs through governance before agents: without compliance clearance, no enterprise contract opens; without enterprise contracts, the ARR trajectory stalls at the est $150M PLG ceiling. Cursor's existing PLG traction makes this buildout fundable and the press release achievable - but only if that sequence holds.

**Minimum Sellable Product**

The MSP is the product a mid-market VP Engineering can approve through IT Security without defaulting to Copilot Enterprise. Applying IDEO's Desirability/Feasibility/Viability filter: the product must be desirable (customers will pay for it at the Business-tier price point), feasible (Cursor can ship it within 12 months with current headcount), and viable (it sustains gross margins above 70% without proprietary model infrastructure).

In scope: SOC 2 Type II certification, SSO and SAML integration, documented data residency controls (contractualized, not just a privacy mode toggle), codebase-indexed multi-file editing (already shipped and differentiated), Composer scoped to supervised tasks with human-in-the-loop confirmation, and a basic admin dashboard with usage and seat reporting.

Out of scope for v1: unsupervised autonomous Composer, JetBrains support, proprietary fine-tuned model layer, org-scale codebase federation above 2,000 engineers, on-premises inference, and CFO-grade productivity benchmarking tooling.

**Effort and Risk for Critical Gaps**

*Enterprise governance (SOC 2 Type II, data residency, audit logs):* Effort: L. Key risk: contractual data commitments require legal investment that moves slower than engineering. Without it: IT Security gatekeepers default to Copilot Enterprise and enterprise SAM stays closed. Skip for v1? No. This is the gate to every mid-market deal.

*Composer reliability for supervised production use:* Effort: XL. Key risk: LLM reliability on complex real-world codebases is not a sprint-addressable problem. Rollback rates must clear below 15% across diverse codebases, not curated demos. Without it: NRR above 120% is implausible and the forward ARR story has no anchor. Skip for v1? Partially - launch with supervised-only scope and communicate that boundary honestly to buyers.

*Enterprise sales motion (AEs, procurement playbooks):* Effort: M. Key risk: PLG-native founders underestimate enterprise procurement complexity; one failed rollout damages the reference base. Without it: 2026 ARR ceiling stays at est $150M. Skip for v1? Possible, but growth stays well below the press release trajectory.

**What Can We Cut? What's Non-Negotiable?**

*Non-Negotiable for v1:* SOC 2 Type II, SSO/SAML, documented data processing agreements, codebase-indexed multi-file editing, supervised Composer, admin usage dashboard. Without these, the MSP is not enterprise-credible and mid-market deals will not close.

*Cut from v1:* Unsupervised autonomous Composer, JetBrains support, proprietary model layer, org-scale codebase federation above 2,000 engineers, on-premises inference, EU/US data residency separation.

*Gray Zone (judgment call required):* Regional data residency separation (EU vs. US) - required to win European enterprise accounts but adds infrastructure complexity; team must decide whether Europe is in scope for the initial enterprise push. Agentic orchestration API for internal platform teams - attracts strategic buyers but risks overcomplicating v1 scope and support burden.

**Gap Analysis Table**

| Press Release Claim | Current Reality | Gap Severity | Action Required |
|---|---|---|---|
| Enterprise procurement closes in under 8 weeks | No compliance package; IT Security blocks most enterprise evaluations today | Critical | Build: SOC 2 Type II, SSO/SAML, contractual data residency |
| Composer reliable for unsupervised production use | Composer functional; real-world rollback rate not publicly benchmarked | Critical | Build: reliability benchmarking, task-scoped guardrails, supervised-only launch scope |
| Top-down enterprise sales motion at scale | Zero field AEs; all revenue via PLG; no procurement playbooks or MSA templates | Major | Hire and build: AE team, MSA templates, reference case study library |
| NRR above 120% | No disclosed cohort retention data; expansion revenue unverified; gross retention plausible | Major | Validate: instrument cohort data before next investor diligence cycle |

**Sources**

Gap analysis and MSP framing informed by prior modules:
- Future Press Release module - ARR targets, governance timeline estimates, and Composer reliability assumptions
- Competitive Landscape module - Copilot Enterprise governance benchmarking and enterprise SAM risk
- Discovery and Validation Plan module - assumption stakes and existential bet framing

Frameworks:
- [IDEO Desirability/Feasibility/Viability](https://designthinking.ideo.com) - applied as MSP filter to distinguish enterprise-credible v1 from aspirational press release vision
- [Hidden Revenue Leaks](https://www.linkedin.com/pulse/hidden-revenue-leaks-test-your-assumptions-sean-o-neill/) - assumption testing applied to gap severity ranking
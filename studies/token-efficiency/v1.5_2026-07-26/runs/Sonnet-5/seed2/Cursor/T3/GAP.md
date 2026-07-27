The Future Press Release describes Cursor as SOC2 Type II certified, with VPC/on-prem routing, full agent-action audit logging, and admin merge gates: none of this exists in the shipped product today. Current reality is a strong agentic editor with no proprietary model and no enterprise trust layer, so the gap is small on the SMB/PLG side (productivity claims already track observed usage) but severe on the Buying Office side that JTBD and Competitive Landscape flagged as Cursor's weakest fit. Applying IDEO's Desirability/Feasibility/Viability lens: desirability for a paid governance layer is unconfirmed (Discovery & Validation Plan has not yet run), feasibility is a real but boundable 12-21 month build/certify cycle, and viability hinges on an enterprise premium nobody has tested. Critical path is SOC2 Type II certification, an audit-bound, calendar-driven dependency that gates VPC/on-prem and most enterprise procurement, and cannot be compressed by adding engineers.

**Minimum Sellable Product (MSP)**

The MSP is not the full FPR vision. It is: agentic multi-file editing (shipped), SSO and Business-tier admin seat controls (shipped or near), a basic exportable audit trail of agent actions (who ran what, when, on which repo), a completed security questionnaire/whitepaper, and SOC2 Type II either certified or in-process with a committed completion date. This is enough to clear a mid-market security review, the "Copilot-blocked, medium-accessibility" beachhead Competitive Landscape flagged as most winnable near-term. Out of scope for MSP: VPC/on-prem routing, a full policy/governance engine, model-agnostic cross-agent governance, and repo-level admin merge gates. Those are the "governance layer" (10x bolder) thesis, not what earns the first enterprise dollar.

**Effort and Risk for Critical Gaps**

- SOC2 Type II certification: Effort L (6-12 months, audit-bound, not purely engineering). Risk: cannot be rushed; delay stalls the entire enterprise pipeline. Without it: SMB/mid-market PLG motion still launches; regulated/large enterprise stays closed.
- VPC/on-prem routing: Effort L-XL (+6-9 months after SOC2, per Future Press Release). Risk: new infra/ops burden Cursor hasn't operated before; diverts engineers from the agent-quality edge that is the proven asset. Without it: v1 still credible for cloud-tolerant mid-market; regulated/air-gapped segment (a small share of SAM per ICP) stays lost.
- Full agent-action audit logging + policy engine: Effort M-L. Risk: scope creep toward the "governance layer" positioning before the core product has proven it. Without it: a basic seat/usage audit log is a credible MSP substitute; the full engine waits for v2.
- Admin merge gates/repo restrictions: Effort M. Risk: built wrong, adds friction to the speed story that is Cursor's real differentiator. Without it: still launchable, since human-in-loop PR review is implicit in current agent UX.

**Non-Negotiable, Cut, Gray Zone**

Non-Negotiable for v1: SOC2 Type II (certified or in-process with a named date), SSO, exportable basic agent-action audit log, completed security questionnaire response. Without these the mid-market beachhead deals won't clear procurement.

Cut from v1: VPC/on-prem routing, full policy/governance engine, model-agnostic cross-agent governance, repo-level admin merge gates. These belong to v2/v3 or the "governance layer" thesis, not the MSP.

Gray zone: whether "SOC2 in progress with a committed date" is sufficient to sell now versus requiring certification in hand; whether a basic audit log satisfies security reviewers who explicitly asked for VPC/on-prem, since JTBD names that as the Platform/Security Engineer's specific trigger. Both need a go/no-go call from sales leadership before GTM commits to the beachhead motion.

| Press Release Claim | Current Reality | Gap Severity | Action Required |
|---|---|---|---|
| SOC2 Type II certified | Not certified; unshipped | Critical | Build (audit-driven) |
| VPC/on-prem routing | Does not exist | Critical | Build/Partner (infra) |
| Full agent-action audit logging | No audit trail today | Major | Build |
| Admin review gates/repo restrictions | Not built; implied only by manual PR review | Major | Build |
| 50% cut in time-to-production | Directionally supported by PLG usage data, unverified at scale | Minor | Validate (data) |

**Sources**

- IDEO Desirability/Feasibility/Viability: https://designthinking.ideo.com - used to frame MSP tradeoffs across the gap categories above.
- Prior module outputs (Future Press Release, Competitive Landscape, JTBD, Discovery & Validation Plan) - basis for current-state facts and beachhead framing cited throughout.
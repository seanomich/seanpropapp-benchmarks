Hamilton Helmer's 7 Powers framework identifies seven distinct sources of durable competitive advantage, structural conditions that allow a business to sustain above-market returns over time, rather than seeing them competed away (see [7 Powers](https://7powers.com/)).

**Overall defensibility read:** DocuSign has 2 Powers at 3 or above for AI Contract Negotiation Workspace: Switching Costs (data-rooted lock-in from existing signed contracts and CLM history) and Scale Economics (near-zero incremental CAC from attach-selling into an installed base). Both are real but neither is fully durable yet, and the initiative's most differentiated potential moat, cross-client clause benchmarking, remains unbuilt. This is a defensible-but-thin posture: enough to sustain a premium in the near term through distribution, not yet enough to guarantee it once basic redlining commoditizes.

| Power | Score (1-5) | Trend | Assessment |
|---|---|---|---|
| Switching Costs | **3** | → | Contract history and CLM/Navigator embedding are data-rooted, not just implementation complexity, so they resist Code Cost Curve erosion. Activity Moat (workflows, integrations). Not yet strengthened by the workspace itself since it is unshipped (Gap Analysis). |
| Scale Economics | **3** | → | GTM scale: attach-selling into Global 2000 accounts already trusting DocuSign with contract data yields near-zero CAC (Value Stack, Elevator Pitch B). Engineering-scale advantages are eroding as AI compresses build cost; this is a distribution advantage, not a cost-to-serve one. |
| Branding | **2** | → | Trust in e-signature legal admissibility is real, but GC risk-aversion toward AI-drafted redlines (JTBD) means that trust has not transferred to the negotiation category. Audit trail unconfirmed, so the "bet your compliance on this vendor" test is unresolved. |
| Cornered Resource | **2** | ↑ (conditional) | DocuSign's historical signed-contract corpus is a potential Proprietary Data Moat, but cross-client benchmarking is unbuilt (Gap Analysis: XL, 18-36mo) and privacy/leakage concerns are unvalidated (Discovery Assumption 5). Upside only if built and cleared legally. |
| Process Power | **2** | ↑ | Existing e-signature audit/compliance infrastructure (Accountability Moat) gives a head start, but negotiation-specific audit logging and explainability are Critical and unbuilt (Gap Analysis), so this power does not yet apply to the initiative itself. |
| Network Effects | **1** | → | No cross-client data network effect exists in the shipped product; Navigator extracts data but does not yet benchmark across clients. This is the intended long-term Proprietary Data Moat but currently aspirational. |
| Counter-Positioning | **1** | → | No business-model conflict prevents Ironclad, Icertis, or Evisort/Workday from building equivalent AI negotiation features; none must cannibalize revenue to compete here. |

**Part B: DIY and Agentic Risks**

| Capability | DIY Risk (Team+AI / Agents Only) | Time & Quality vs. DocuSign | What They'd Miss |
|---|---|---|---|
| Clause suggestion / first-pass redlining | High / Medium | Weeks; near-parity quality (Complexity Moat here is shallow) | System of record integration, version governance |
| Audit trail & explainability | Medium / Low | 12+ months; DocuSign itself hasn't shipped this either | GC-grade legal defensibility, jurisdiction-specific logic |
| Cross-client clause benchmarking | Low / Low | 24-36 months even for DocuSign; near-impossible for a single-tenant DIY build | Data volume; no prospect has DocuSign's cross-client corpus |
| Signature/CLM system-of-record tie-in | Low / Low | DocuSign's installed base is the actual barrier, not the code | Years of executed contract history that will not migrate |

Your team can absolutely ship a redlining prototype in three months, Cursor and Claude make that layer genuinely commoditized, and DocuSign should not pretend otherwise; that pricing pressure is real and arrives within the year regardless of what DocuSign does. But a prototype is not a system: the moment that redline needs to survive a GC's liability review, you need audit-grade logging, jurisdiction-aware fallback clauses, and defensible version history, none of which is a coding problem, it is a legal-operations hardening problem that DocuSign itself has not finished in 18 months of runway (Gap Analysis).

The harder question is where the contract data lives afterward. Your build starts from zero executed agreements; DocuSign's negotiation layer, if it ships, starts from a signature/CLM installed base already holding your organization's contract history. That is the actual subscription you are paying for: not the drafting assist, but not having to re-platform years of agreements to get it.

So the honest answer is: build the cheap part yourself if you want, and expect it to erode our pricing on plain redlining within 12 months regardless. But do not conflate that with replacing the system of record, that is a 24-36 month effort even for us, and today neither of us has proven the cross-client benchmarking data advantage that would justify a premium once redlining itself is free.

**Part C: Riskiest Assumptions**

1. **GCs approve AI-assisted redlines at scale.** Must be true: audit trail and explainability actually ship, not just clause suggestion, and a peer-validated case study demonstrates the AI held up in a real dispute or audit (JTBD, Discovery Assumption 1). Credibility: moderate. DocuSign has the compliance operational DNA from e-signature but no confirmed product roadmap commitment (Initial Framing); this is the single largest unproven variable.

2. **Cross-client benchmarking is buildable without leaking counterparty terms.** Must be true: legal/privacy review clears cross-tenant data use, and the resulting benchmarks are differentiated enough to justify premium pricing once basic redlining is free (Value Stack). Credibility: low-moderate. This is unbuilt, unscoped, and explicitly deprioritized to v2/v3 (Gap Analysis), meaning DocuSign's only structurally durable moat candidate is furthest from execution.

3. **5-15% adjacent-SaaS attach rates transfer to a slow, risk-averse legal-tech buyer.** Must be true: Enterprise Legal Ops (largest, most accessible segment) converts at or near that rate within 12-24 months (TAM, Discovery Assumption 4). Credibility: moderate. DocuSign's distribution reduces CAC risk, but legal buyers historically adopt AI slower than sales or marketing functions, and no attach data yet exists to confirm the rate.

Net credibility: DocuSign has the distribution and adjacent compliance capability to plausibly execute, but leadership has not yet committed the initiative to shipped, funded status (Elevator Pitch B: "feature not fundable initiative" objection unresolved). Enterprise value creation here depends on converting distribution advantage into the two unbuilt moats (audit trust, cross-client data), not on the redlining feature itself, which will be commoditized within 12 months regardless of DocuSign's actions.
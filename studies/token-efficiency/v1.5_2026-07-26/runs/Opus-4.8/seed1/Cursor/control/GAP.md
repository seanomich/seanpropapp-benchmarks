**Gap Executive Summary**

The gap between the June 2028 vision and Cursor today is moderate on the editor and narrow-to-wide on everything that justifies a platform multiple. The codebase-aware editing and self-serve adoption in the press release already exist and drive est $500M+ ARR; that half of the story is shipped. The real gap is the governance, agent-API, and enterprise-controls layer the release implies (audit logs at parity, residency, a first-class governable agent CLI, proprietary models that cut margin leakage) plus the unproven claim that enterprises pay a durable premium over bundled Copilot. The critical path is not better autocomplete; it is shipping the governed, multi-model automation substrate before the labs make their CLIs enterprise-governable.

**Minimum Sellable Product (MSP)**

The minimum a digital-native 50–2,000-dev org would actually pay Business/Enterprise dollars for today:

In: codebase-aware multi-file editing and agentic Composer flows on large repos (exists); multi-model routing/neutrality (exists); SSO, role-based policy, audit logs, and per-team usage analytics sufficient to pass a standard SOC 2-style security review (partially exists, must harden); seat-based pricing with transparent usage pooling; a quarter-long side-by-side trial harness that produces the merged-PR throughput delta the buyer uses to justify spend.

Out of MSP (v2+): a fully governable agent API/CLI wired into CI/CD; on-prem/sovereign/air-gapped deployment; deep proprietary-model independence; autonomous ticket-to-PR. The MSP wins the developer-led land and the first governed enterprise expansion. It does not yet win the regulated segment or the automation-substrate budget, and that is acceptable for a credible v1 because those are where revenue is largest but accessibility is lowest.

**Effort and Risk for Critical Gaps**

**Enterprise governance parity (audit, granular policy, residency options)** - Effort M. Risk: security review remains the enterprise gate; under-investing here caps deals at team-level sprawl. Without it: v1 still launches on bottoms-up plus mid-market, but enterprise NRR stalls.

**Governable agent API/CLI (automation substrate)** - Effort L. Risk: this is the disintermediation flank; lab CLIs serve it natively, so a late or thin API cedes the layer where value migrates. Without it: v1 is credible as an IDE, but the platform-multiple thesis is unproven and the agentic-builder persona defaults to Claude Code/Codex.

**Proprietary Composer-class model depth (margin protection)** - Effort XL. Risk: gross margin stays exposed to upstream model pricing; suppliers who also compete can squeeze. Without it: v1 launches fine, but unit economics and the defensibility answer to the board remain weak.

**Durable premium over bundled Copilot (commercial, not technical)** - Effort M (proof, not build). Risk: if the throughput gap does not hold on the buyer's own repos, the wedge collapses to price-elastic prosumer. Without validated proof: do not launch the enterprise motion at scale.

**What Can We Cut from v1? What's Non-Negotiable?**

**Non-Negotiable for v1:** codebase-aware multi-file editing on large repos; model neutrality/routing; SSO + audit logs + usage analytics adequate for security sign-off; the side-by-side trial that quantifies merged-PR lift. Without these the MSP is not credible and the "why not free Copilot" objection wins.

**Cut from v1 (defer to v2/v3):** fully governable agent API/CI/CD integration depth; on-prem/sovereign/air-gapped; autonomous ticket-to-PR; the most ambitious proprietary-model independence. These appear in the 2028 release as direction, not as launch requirements.

**Gray zone (team judgment call):** how deep the agent API must be at launch (a thin programmatic surface may be enough to hold the agentic builder for 12 months, or may invite disintermediation if too thin); whether residency/certifications are v1 table-stakes for the specific target accounts; how much Composer-model inference must run in-house before margin claims are defensible. Flag all three for design-partner discussion.

**Gap Analysis Table**

| Press Release Claim | Current Reality | Severity | Action |
|---|---|---|---|
| Governed rollout: SSO, audit logs, residency passes security review | SSO and basic admin exist; audit/residency/certs maturing, not at incumbent parity | Critical | Build |
| Governable agent calls wired into CI/CD pipelines | Primarily GUI IDE; first-class agent API/CLI still a gap | Critical | Build/Partner |
| Model-neutral, low lock-in, margin-protected | Routing exists; still buys frontier models from competitors; Composer depth limited | Major | Build |
| ~25% merged-PR throughput lift justifies premium vs bundle | Plausible but unvalidated; attitudinal, not behaviorally proven at scale | Major | Validate (trial) |
| Regulated/air-gapped supported | Excluded by current cloud-permissive posture | Minor (for v1) | Defer/Partner |

Sources:
- IDEO Desirability/Feasibility/Viability: https://designthinking.ideo.com - in/out scoping of MSP and gray-zone calls
- Amazon Working Backwards: https://www.aboutamazon.com/news/workplace/working-backwards - press-release-vs-reality gap method
- [Cursor](https://www.cursor.com) - current product scope and pricing (marketing-sourced, treat as estimate)
- Prior modules (Future Press Release, Competitive Landscape, JTBD, Discovery & Validation) - vision claims, agent-API gap, and the validation status of the throughput premium
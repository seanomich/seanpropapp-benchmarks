The gap between Cursor's 2028 press release and Cursor's product today is significant but not fatal: the interactive editing and multi-file agent experience the release leans on (Elena Cortez's quote) is largely real today, while the governed, cross-model audit and attribution layer underpinning the CTO narrative (Dana Ruiz's quote) and the CI/CD-trusted automation layer (the excluded Platform Engineer quote) do not yet exist, per the JTBD and Customer Quotes modules. The critical path runs through building enterprise-grade audit/attribution infrastructure before Anthropic or OpenAI close that gap natively with their own first-party CLI agents, since Cursor is racing its own model suppliers on this specific capability. This is a 12-24 month infrastructure build, not a feature sprint, and the entire enterprise premium-pricing thesis depends on it landing credibly.

**Minimum Sellable Product (MSP)**

The MSP is not the full governed multi-model control plane described in the press release. It is: (1) today's interactive editor and multi-file agent experience, already differentiated and paying customers exist; (2) a basic per-session log showing which model generated which change, exportable but not yet SOC 2-audited or compliance-grade; (3) usage-based cost visibility by model, so a CTO can show directional cost-per-feature data in a budget review, even without full board-grade reporting. Out of scope for MSP: real-time CI/CD-embedded automation trusted enough to run unsupervised, formal compliance certifications tied to the audit trail, and any claim of full cross-model "forensic attribution." This MSP is sellable into the mid-market bottom-up motion today; it is not yet sellable as the enterprise governance platform the release describes.

**Effort and Risk for Critical Gaps**

*Cross-model audit/attribution trail (Critical):* Effort L. Risk: building compliance-grade logging that survives a real audit is harder than a UI feature, requires legal/compliance input, not just engineering. Without it: v1 launches, but only into mid-market; the enterprise CTO narrative in the press release cannot be sold credibly yet.

*CLI/background-agent stability and auditability vs. Claude Code/Codex CLI (Critical):* Effort XL. Risk: this is an infrastructure fight against Cursor's own model suppliers, who control the underlying inference and can out-invest on their own CLI. Without it: Platform/DevOps persona defaults to first-party tools; Cursor stays an editor company, not an automation platform.

*Enterprise procurement-grade compliance (SOC 2 exportable, CI/CD-trusted) (Major):* Effort L. Risk: certification timelines are fixed and cannot be compressed by engineering effort alone. Without it: enterprise deals stall in security review regardless of product quality.

*Durable pricing/lock-in defense against Microsoft EA bundling (Major):* Effort M (commercial, not engineering). Risk: this is a distribution and contracting problem, not a product one; no amount of feature-building fixes it. Without it: SAM shrinks as Microsoft bundles more aggressively.

**What Can We Cut from v1? What's Non-Negotiable?**

**Non-Negotiable for v1:** reliable multi-file agentic editing (already the proven wedge), model-agnostic routing across Claude/GPT/Gemini, and basic per-session model attribution logging that a CTO can point to, even if not compliance-certified.

**Cut from v1:** full compliance-grade audit trail (SOC 2-mapped, board-exportable reporting), CI/CD-embedded unsupervised automation, and any explicit "forensic attribution" or "prove who wrote this line" marketing claim. These belong in v2/v3 once the underlying infrastructure exists.

**Gray zone:** whether to ship a "good enough" audit log now and market it cautiously to build enterprise pipeline early (revenue risk if it doesn't hold up in diligence), versus withholding the enterprise pitch entirely until certification lands (growth risk of ceding the window to competitors). Also gray: how much CLI/automation investment to make before validating that Platform/DevOps engineers actually prefer Cursor over Claude Code at feature parity, an unvalidated JTBD assumption.

| Press Release Claim | Current Reality | Gap Severity | Action Required |
|---|---|---|---|
| Unified governed audit trail across all AI-authored code | No compliance-grade cross-model attribution exists today | Critical | Build |
| CLI/background agents trusted enough for CI/CD automation | Trails Claude Code/Codex CLI on stability and auditability | Critical | Build, possibly Partner on infra |
| CTO shows board cost-per-feature/cycle-time data | Usage-based cost data exists but not board-grade reporting | Major | Build |
| Enterprise SOC 2/compliance-grade controls for AI authorship | Standard SOC 2 exists; attribution-specific certification does not | Major | Build |
| Reliable multi-file agentic refactors, minutes not days | Largely true today, proven differentiator | Minor | None, maintain |

**Sources**
- IDEO Desirability/Feasibility/Viability: https://designthinking.ideo.com - used to frame the audit/attribution and CLI gaps as feasibility risks distinct from the desirability assumptions already tested in the Discovery & Validation Plan.
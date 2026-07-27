**Gap Executive Summary**
The press release describes a governed, model-agnostic platform (the "Row B" control plane: self-host, enterprise admin/security console, first-class headless API/CLI) that Cursor today has largely not built. Cursor's current reality is a beloved bottom-up editor with codebase-aware agent mode, weak enterprise governance, no self-hosting, and no production headless surface. The gap is significant but bounded: the velocity engine and demand wedge already exist, so the work is additive (build the control plane around a proven core), not foundational. The critical path runs through headless API and enterprise security controls, because those gate both enterprise NRR and the disintermediation defense against Anthropic/OpenAI CLIs.

**Minimum Sellable Product (MSP)**
The minimum a security-conscious mid-market buyer (20–2,000 engineers) would actually pay enterprise pricing for, not just an MVP for learning:
In: (1) the existing codebase-aware agent and editor (already strong, the reason anyone shows up); (2) an enterprise admin console with SSO/SAML, role-based access, usage analytics, and per-team spend caps; (3) a contractual and technical no-training guarantee plus SOC 2 Type II and audit logs; (4) model-agnostic switching exposed as a configurable policy, not a hidden default; (5) a documented, supported headless CLI that runs the same agent unattended in CI.
Out of MSP (defer): full air-gapped/on-prem self-hosting (VPC/private-cloud deployment can stand in for v1), a broad public API platform with marketplace/extensions, and non-VS-Code editor support. The MSP sells governance and programmability "good enough to pass review and script," not the complete vision.

**Effort and Risk for Critical Gaps**

Headless API/CLI (Critical). Effort: L. Risk: model providers ship a better-supported CLI first and the job migrates upstream to Cursor's own suppliers. If not closed: v1 is credible to engineers but loses the 12-month orchestration battleground; defensibility thesis weakens materially.

Enterprise admin/security console (Critical). Effort: L–XL. Risk: parity with GitHub Enterprise is a moving target; under-building stalls CISO sign-off. If not closed: no enterprise v1 at all; revenue stays prosumer/team and ARPU caps out.

Self-hosting / VPC isolation (Major). Effort: XL. Risk: deep architectural rework, slow, margin-dilutive. If not closed: can still launch a credible v1 using VPC-isolated cloud plus no-training guarantees for most digital-native buyers; only fully regulated/air-gapped accounts are lost (already out of ICP).

Model-agnostic switching as governed policy (Major). Effort: M. Risk: upstream pricing/quality changes erode the cost-arbitrage pitch. If not closed: v1 still launches, but loses the margin-control narrative to VP Eng and FinOps.

Verified unit economics: post-inference gross margin and enterprise NRR (Critical for investor, not for product launch). Effort: S (instrument and measure). Risk: data reveals thin margin or weak NRR, repricing the est $9–10B valuation. This is diligence, not build.

**What Can We Cut from v1? What's Non-Negotiable?**
Non-Negotiable for v1: codebase-aware agent (the wedge); SSO/RBAC/usage analytics/spend caps; no-training guarantee plus SOC 2 and audit logs; supported headless CLI. Without these, no enterprise pays and the disintermediation defense is empty.
Cut from v1 (defer to v2/v3): full air-gapped on-prem; broad public API platform and third-party extension marketplace; non-VS-Code editor support; multi-region sovereign hosting.
Gray zone (team judgment call): depth of self-hosting in v1 (VPC-only vs true single-tenant) trades enterprise reach against XL effort and margin; whether headless ships as supported CLI only or a full programmatic API in v1; how many models to certify for governed switching at launch.

Mapping to IDEO Desirability/Feasibility/Viability: engineer desirability is proven; enterprise/CISO desirability is asserted, not validated (see Discovery Plan). Feasibility risk concentrates in self-hosting (XL) and console parity. Viability is the open question: post-inference margin and NRR determine whether the gap, once closed, sustains the multiple.

**Gap Analysis Table**

| Press Release Claim | Current Reality | Gap Severity | Action |
|---|---|---|---|
| Self-hosted, auditable controls; CISO approves company-wide rollout | No self-hosting; weak admin/audit; rollout blocked | Critical | Build (VPC v1, on-prem later) |
| Headless capability called from pipelines | No production headless API/CLI | Critical | Build |
| Model-agnostic switching as governed cost lever | Multi-model exists; not governed/policy-controlled | Major | Build |
| Enterprise console matching GitHub Enterprise (SSO, caps) | Partial team admin only | Critical | Build/Partner |
| 40% more PRs/engineer; payback in year one | Plausible from agent mode; unvalidated, unmeasured | Major | Build (instrument) + validate |

Sources
- IDEO Desirability/Feasibility/Viability: https://designthinking.ideo.com - framework for classifying the gap risks.
- Jobs To Be Done: https://hbr.org/2016/09/know-your-customers-jobs-to-be-done - persona job framing for MSP scope.
- Prior modules (Future Press Release, Competitive Landscape, Discovery & Validation Plan) - Row B definition, threat timing, validation gates.
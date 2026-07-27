**Gap Executive Summary**

The press release describes a unified platform where flag exposure, adoption measurement, and self-serve rollout control operate on a single data model inside a single UI. At acquisition close, none of that exists: two separate codebases, two identity systems, two event schemas, two GTM organizations, and two contract structures. The gap is significant but not fatal - the core technology is buildable, and the est 500-1,000 dual-contract accounts provide a near-term revenue anchor that does not require the full platform vision to be ready. The critical path is identity resolution first, then a read-only unified view, then self-serve controls; each layer depends on the prior one being stable before it can ship.

**Minimum Sellable Product (MSP)**

The MSP is the minimum configuration a VP Product or VP Engineering will pay for under a single combined contract.

In scope for MSP: LaunchDarkly flag evaluation events streamed into Pendo analytics with a validated identity join (same user ID across both systems). A read-only unified view in Pendo showing flag exposure alongside feature adoption funnels, no self-serve flag control required at this stage. A consolidated enterprise contract covering both products under one renewal and one CSM. Combined SOC2 Type II documentation (both products already hold this; it is a process exercise, not a rebuild).

Out of scope for MSP: Self-serve flag targeting from the Pendo PM dashboard. Real-time unified flag-plus-analytics workspace. FedRAMP combined coverage. Automated identity mapping without professional services. Shared new-logo pricing tiers.

**Effort and Risk for Critical Gaps**

Applying IDEO's Desirability/Feasibility/Viability lens to the three gaps that can individually kill the thesis:

**Unified identity resolution and event join** - Effort: L. Key risk: Enterprise accounts frequently use different user ID schemas in each tool (email in Pendo, UUID in LaunchDarkly). A failed join produces inaccurate data that damages trust faster than no integration at all - a Feasibility failure with direct Viability consequences. Can we launch v1 without this? No. Every other platform promise depends on this layer being correct.

**Self-serve rollout control in Pendo UI** - Effort: XL. Key risk: Requires embedding LaunchDarkly's flag targeting logic into Pendo's product layer - not a thin API wrapper. Integration scope can balloon and delay the unified data model, which matters more for the MSP. Can we cut from v1? Yes. Read-only flag state in Pendo is enough for initial cross-sell; self-serve targeting is v2.

**Coordinated two-buyer sales motion** - Effort: M. Key risk: Two separate CS and sales organizations with misaligned commission structures will default to protecting existing renewals rather than co-selling. This is a people and incentive problem, not a technology problem, and it kills cross-sell velocity before any product is shipped. A Desirability gap that is validated in Discovery becomes a Viability problem if the GTM org is not restructured at close.

**Non-Negotiable for v1 / Cut from v1 / Gray Zone**

**Non-Negotiable for v1:** Identity-resolved event join between LaunchDarkly and Pendo analytics. Read-only unified view of flag state alongside adoption funnels. Consolidated enterprise contract structure and single CSM for existing dual-contract accounts. Combined SOC2 documentation.

**Cut from v1:** Self-serve rollout control in the Pendo PM dashboard. Full real-time unified dashboard. FedRAMP combined coverage (LaunchDarkly holds it; Pendo does not - closing this gap is a 12-24 month compliance investment). Automated identity mapping for greenfield net new accounts.

**Gray zone:** In-app experimentation results surfaced alongside flag data (depends on how far the event join can extend before v2). Eight-to-twelve-week implementation SLA for combined platform for net new logos (achievable for existing dual-contract accounts, not credibly for greenfield in year one - flag for leadership before committing in sales conversations).

**Gap Analysis Table**

| Press Release Claim | Current Reality | Gap Severity | Action Required |
|---|---|---|---|
| Single flag-to-adoption data model; one event stream | Two separate event schemas; identity join built ad hoc by customers via API | Critical | Build: shared streaming pipeline with identity resolution |
| Self-serve rollout control in Pendo PM dashboard | All targeting changes require LaunchDarkly UI or engineering tickets | Critical | Build (v2): embed flag targeting in Pendo UI |
| 8-12 week combined platform implementation | Two separate onboarding tracks; identity mismatch common in enterprise | Major | Build + Partner: professional services bridge for identity resolution |
| Combined SOC2, HIPAA, FedRAMP certification set | LaunchDarkly holds FedRAMP; Pendo does not | Major | Build: Pendo FedRAMP authorization, est 12-24 months |
| One consolidated contract and CSM | Two contracts, renewal cycles, and CS organizations | Major | Process: unified commercial structure at close |

**Sources**

- [IDEO Desirability/Feasibility/Viability](https://designthinking.ideo.com) - framework applied to gap severity classification and MSP scoping
- Prior module outputs (Future Press Release, JTBD, Competitive Landscape, Discovery and Validation Plan) - press release claims and current state baseline
- [Hidden Revenue Leaks: Test Your Assumptions](https://www.linkedin.com/pulse/hidden-revenue-leaks-test-your-assumptions-sean-o-neill/) - assumption-testing lens applied to v1 scoping decisions
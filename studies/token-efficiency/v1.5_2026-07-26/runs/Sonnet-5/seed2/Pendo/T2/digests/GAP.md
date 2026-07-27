**DIGEST — Gap Analysis (Pendo × LaunchDarkly)**

**Core gap:** Press release promises unified single-screen platform w/ native flag-to-usage correlation, same-day rollback, "hours to minutes" incident detection. Reality: two separately-coded, separately-sold products, no shipped integration beyond marketing layer. Critical path asset: unified SDK/event schema (not "two products, one badge").

**Framework:** IDEO Desirability/Feasibility/Viability. Desirability = strong (PM flag-exposure-in-analytics job validated, quote: James Okafor). Feasibility = open question (no prior deep two-codebase merger at this scale). Viability = hinges on undisclosed customer overlap + whether PM/eng budgets combine.

**MSP (decision):** Lightweight API-level integration — LaunchDarkly flag state/exposure events surface inside Pendo analytics (and vice versa). Both products keep existing SDKs/contracts/roadmaps. Excludes: unified SDK, AI-workload kill-switch, regulated audit trail. Sellable claim: "see flags and usage together" — NOT "the release-decision platform."

**Effort/Risk ratings:**
- Unified SDK/event schema: **XL**; risk = data-model divergence, may exceed 12–24mo window; w/o it → API-only v1, soften "one platform" language.
- Real-time usage-impact signal in flag UI: **L**; risk = latency/false positives triggering bad rollbacks; w/o it → delayed (not real-time) correlation, Priya Raman's "hours to minutes" becomes aspirational.
- Regulated audit-trail/RBAC parity: **L-M**; risk = data-governance, not eng; w/o it → v1 excludes regulated enterprise (consistent w/ low ICP fit already).
- AI-workload/agentic kill-switch: **M**, low-confidence (labs-stage); deferred to v2/v3.

**Non-negotiable v1:** flag-exposure visible in Pendo analytics; existing contracts/SDKs untouched; no forced re-instrumentation.
**Cut from v1:** unified SDK, AI kill-switch, audit trail, single merged pricing contract.
**Gray zone (needs explicit call):** single-contract packaging for net-new non-overlapping customers pre-unification; direct sales motion for platform-eng buyer before SDK unifies.

**Gap table:** Unified platform/single screen = Critical/Build; same-day rollback via native correlation = Critical/Build; "hours to minutes" detection = Major/Build; SOC 2 audit trail = Major/Build-Partner (cert exists, feature doesn't).
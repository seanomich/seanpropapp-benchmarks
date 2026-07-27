# DIGEST: Gap Analysis

**Status:** No acquisition closed. Pendo/LaunchDarkly = two independently operated SaaS cos (separate codebases, billing, contracts). Press release vision = unconfirmed hypothetical thesis, not signed transaction.

**Vision vs reality:** PR claims governed single data model in 12-18 months; reality = two never-integrated point products.

**Critical path (3 sequential gates):**
1. Close deal (external risk, not engineering-controlled)
2. Build lightweight flag-to-adoption data connector, no LD DevOps disruption (engineering-controlled, predictable)
3. Resolve FedRAMP boundary status of connected analytics layer (external, assessor-dependent)

**MSP (Minimum Sellable Product) — IN:** closed acquisition; one-way event feed (LD flag-state: rollout%, on/off, targeting rules → webhook/API → Pendo dashboard alongside adoption analytics); sold only to existing dual Pendo+LD customers, opt-in, one team at a time; LD console/workflow fully unchanged, zero migration.
**OUT:** unified data model/system of record; FedRAMP-authorized analytics layer; consolidated billing; cross-customer benchmarking; net-new joint sales motion.

**Effort/Risk (Desirability/Feasibility/Viability lens, IDEO):**
- Deal close: **XL, Critical** — no confirmed terms/valuation/sponsor; precondition for all else
- Data connector: **L, Critical** — needs identity resolution (LD projects/envs ↔ Pendo accounts/users); core MSP deliverable
- FedRAMP determination: **XL, Critical for regulated segment only** — typically 12-18+ months; non-regulated v1 launch unaffected; regulated GTM (Dana Whitfield persona) waits for v2
- DevOps-safe opt-in UX: **M, Major** — forced-migration perception = top attrition risk; must be architectural, not just messaging
- Consolidated billing/quoting: **M, Major** — systems risk only; separate contracts persist per PR's own commitment

**Non-negotiable v1:** closed deal; one-way connector; zero-disruption guarantee; security/data-flow review.
**Cut from v1:** unified data model; FedRAMP analytics layer; cross-customer "credit bureau" benchmarking; unified billing; new-joint-customer sales motion.
**Gray zone:** net-new consolidated quoting (v1 vs v2, sales judgment); onboarding white-glove vs self-serve depth.

**Table severities:** governed data model=Critical/Build; FedRAMP=Critical/Partner; opt-in analytics=Critical/Build; consolidated quote=Major/Build-Buy; cross-customer benchmarking=Minor/deferred v2-v3.
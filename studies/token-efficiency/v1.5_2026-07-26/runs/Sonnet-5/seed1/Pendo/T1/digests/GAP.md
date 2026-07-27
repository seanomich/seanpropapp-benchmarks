**DIGEST — Gap Analysis (Pendo/LaunchDarkly bundling, pre-close)**

**Context**: Future PR claims unified "product delivery cloud" (one event stream, one contract, enterprise governance = standalone LaunchDarkly). Reality: 2 codebases, 2 data models, 2 buyer motions (PM vs. VP Engineering), no shared billing/entitlements.

**Framework**: IDEO Desirability/Feasibility/Viability. Desirability: CPO fit 4/5. UI-bundle feasibility: strong now. "One data model" feasibility/viability: unproven — don't sell as present fact. VP Eng JTBD score for bundling: 2/5.

**MSP — In**: one contract/renewal/invoice; SSO/single login; side-by-side (not merged) dashboard; existing LD SDKs/API and Pendo analytics untouched; consolidated mid-market CS motion.
**MSP — Out**: unified event schema, new governance/audit layer, VP Eng enterprise motion, blended usage pricing engine, "one data model" claims.

**Gaps (effort/risk/if-unclosed)**:
- Unified event stream: XL. Risk: Statsig already ships native bundle. If unclosed → launch as "connected" not "unified," drop one-data-model claim.
- Enterprise governance/audit parity: L. Risk: enterprise VP Eng defaults to Statsig/OSS. If unclosed → no MSP impact, blocks enterprise expansion only.
- VP Eng acceptance/enterprise motion: L (GTM). If unclosed → launch via existing PM-led motion; enterprise = v2.
- Blended billing: M. If unclosed → two line items, one invoice.
- Cross-account benchmarking (LD's differentiator): M, low risk, no MSP impact.

**Non-negotiable**: single contract/invoice, SSO, cross-product reporting, each product's existing SLA/SOC 2 preserved separately.
**Cut from v1**: unified schema, blended pricing engine, new governance layer, VP Eng motion, "product delivery cloud" narrative.
**Open/gray**: dashboard integration depth needed to call it "connected"; recertification need for bundle w/o merged backend — Legal/Security must weigh in pre-launch.
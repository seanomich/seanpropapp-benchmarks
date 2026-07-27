**Gap Executive Summary**

The Future Press Release describes a unified platform where product and engineering teams share a single system of record connecting flag state to behavioral outcomes. Today that platform does not exist: Pendo and LaunchDarkly are two separate products with incompatible event schemas, different identity resolution models, and distinct buyer relationships. The gap is significant but closeable within 24-30 months. The critical path is a shared identity and event schema (est 12-18 months) that converts "two products on one invoice" into a defensible platform before Statsig captures the early-adopter beachhead.

**Minimum Sellable Product (MSP)**

A single dashboard showing LaunchDarkly flag state alongside Pendo adoption metrics for the same feature, joined by a reliable shared user identity layer. That is it. Not self-serve PM targeting, not automated flag lifecycle, not warehouse connectors. The MSP is a read-only correlation view ("this feature is at 40% rollout, showing 28% activation") with no manual export required. Customers paying $80K-$150K for both products today would sign a combined contract for this if identity resolution is reliable and data latency is under one hour. Everything else is v2 or v3.

**Effort and Risk for Critical Gaps**

**Gap 1 - Shared Event Schema and Identity Resolution**
Effort: XL (est 12-18 months, 8-12 engineers). Key risk: Pendo uses session-based identity; LaunchDarkly uses key-based targeting. Resolving without a solid join layer produces false-positive adoption correlations that destroy trust faster than two separate tools do. Cannot skip: the MSP dashboard is unreliable without it and customers churn within two renewals.

**Gap 2 - Unified Buyer Motion (CPO and VP Eng co-selling)**
Effort: M (6-12 months, sales enablement and comp restructuring). Key risk: today Pendo's AEs sell to CPO; LaunchDarkly's AEs sell to VP Engineering. Neither team is trained or compensated to co-sell. Cannot skip: combined contracts stall at renewal without joint coverage and aligned quota structures.

**Gap 3 - Self-Serve Flag Targeting for PMs**
Effort: L (9-12 months, 4-6 engineers). Key risk: a simplified PM targeting UI must not break enterprise governance controls. Can skip for v1: the PM JTBD is real but the Buying Office (CPO and VP Eng) can close the deal without it. Defer to v2.

**Non-Negotiable for v1**

- Shared identity resolution connecting Pendo user identity to LaunchDarkly targeting keys (no MSP without this)
- Correlated flag-state-to-adoption dashboard with sub-1-hour data freshness
- Single combined contract and joint customer success coverage
- SOC 2 compliance maintained across the combined product surface

**Cut from v1**

- Self-serve flag targeting from Pendo UI (PM JTBD; defer to v2, est month 18)
- Automated flag lifecycle management and staleness detection (Engineering Director JTBD; defer to v2)
- Warehouse-native connectors for Snowflake and BigQuery (defer to v3, est month 30)
- AI rollout management for model variant deployment (greenfield; v3 or beyond)

**Gray Zone (judgment call required)**

Experimentation (A/B) surface: unifying in v1 adds 6-9 months to the roadmap but strengthens the Statsig competitive response materially. Recommend deferring unless early adopter interviews from the Discovery module surface experimentation as a top-3 switching trigger. Pricing model unification (bundled SKU vs. separate SKUs) must be resolved before the first combined contract signs or the "single platform" positioning is undermined at the point of sale.

**Gap Analysis Table**

| Press Release Claim | Current Reality | Gap Severity | Action Required |
|---|---|---|---|
| "Flag state and adoption data in one view" | Incompatible event schemas, no shared identity layer across both platforms | Critical | Build - shared event schema and identity resolution, est 12-18 months |
| "Single contract for product and engineering teams" | Separate contracts, separate AE teams, misaligned compensation | Critical | Build - unified GTM motion and comp redesign, est 6-12 months |
| "PM adjusts rollout targeting without an engineering ticket" | LaunchDarkly targeting requires SDK-level access; no simplified PM UI | Major | Build - simplified targeting UI, est 9-12 months; deferrable to v2 |
| "Automated flag lifecycle management eliminates technical debt" | No staleness detection or ownership enforcement in either product today | Major | Build - lifecycle automation, est 12-18 months; deferrable to v2 |
| "Warehouse-native connectors for Snowflake and BigQuery" | Separate API connectors exist; no unified schema across the combined platform | Minor | Build - unified connector, est 18-24 months; v3 priority |

**Sources**

- [IDEO Desirability/Feasibility/Viability](https://designthinking.ideo.com) - three-dimension structure applied to gap categorization and MSP scope
- [When Code Gets Cheap, What Comes After SaaS? - Sean O'Neill](https://www.linkedin.com/pulse/when-code-gets-cheap-what-comes-after-saas-sean-o-neill-kfsve/) - consolidation vs. capability framing applied to MSP scope decision
- Prior module outputs (JTBD, Competitive Landscape, Internal FAQ) - gap severity calibration and deferral sequencing
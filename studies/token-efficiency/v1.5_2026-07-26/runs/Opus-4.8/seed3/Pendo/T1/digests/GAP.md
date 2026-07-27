# DIGEST — Gap Analysis

**Thesis / Critical Path**
- Press release target: June 2028 unified platform; single merged SDK emits flags + analytics together → longitudinal, pre-joined exposure-to-adoption dataset, queryable in hours.
- Today: Pendo + LaunchDarkly = 2 companies, 2 SDKs, 2 data models, 2 buyer wallets.
- Critical path = ONE asset: merged SDK + unified data layer. This is the longest pole; converts cross-sell → platform re-rate. Governance/BI/GTM = achievable engineering.

**MSP (combined entity)**
- (1) one SDK emitting flag-evaluation + product-analytics events under shared identity/event schema; (2) out-of-box "exposure cohort" view in Pendo splitting adoption by flag state, refreshed within hours; (3) LaunchDarkly rollback/edge-delivery preserved at full fidelity.
- In scope: the join, cohort view, identity reconciliation, one warehouse connector (Snowflake), SOC 2-grade access logging.
- Out of scope: full experimentation engine, agent API, multi-warehouse, advanced statistical inference, deep roadmapping.
- Buyer: consolidation-pressured mid-market B2B SaaS, 500–2,000 employees, running LaunchDarkly + Amplitude/Pendo; pays at renewal (deletes DIY join, collapses 2–4 invoices into one).

**Gap Effort/Risk + DECISIONS**
- Merged SDK + unified event/identity: Effort XL. Gates deal valuation. Non-negotiable.
- Pre-joined dataset (sub-hour): Effort L (given SDK). Decision: batch/overnight v1 acceptable — degraded but sellable. Highest-leverage gray-zone call.
- Single buyer/budget bridge: Effort M (commercial). NOT launch blocker; growth-rate blocker. Wedge = CFO/procurement bundled-savings at renewal.
- Enterprise governance/audit at edge scale: Effort M, risk low. Launch mid-market first; enterprise = v2.

**v1 Scope DECISIONS**
- Non-negotiable: merged SDK (common runtimes first OK), exposure-cohort view, preserved LD rollback/edge, one warehouse connector, access logging.
- Cut to v2/v3: experimentation/stat-sig (Statsig parity), agent API, multi-warehouse/BI breadth, roadmapping, advanced inference.
- Gray zone (decide pre-engineering): sub-hour vs overnight batch; SDK runtime coverage order; whether experimentation needed to blunt Statsig at point of sale.

**Severity Verdict**
- 2 Critical rows (merged SDK; pre-joined dataset) = Build. Buyer-bridge = Major/Partner. Rollback = Minor/preserve. Governance = Major/Build.
- Absent both Criticals: cross-sell at point-tool multiple, NOT platform re-rate.
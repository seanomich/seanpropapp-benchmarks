Hamilton Helmer's 7 Powers is a strategic model identifying the seven sources of durable competitive advantage that let a business sustain above-normal returns over time (see [7 Powers](https://7powers.com/)).

**Overall defensibility read.** For the AI Contract Negotiation Workspace specifically, DocuSign has **two** Powers at 3 or above: Switching Costs (3, driven by point-of-signature embedding and Navigator's repository of executed agreements that do not transfer) and Branding (3, the "would you bet your signature on this vendor" trust premium across 1.6M customers). Scale Economics in go-to-market is borderline but does not yet clear the bar for the negotiation layer itself. This is a modest-but-real defensibility posture: enough to sustain an NDR-lifting attach, not enough to claim the negotiation category against Ironclad.

| Power | Score (1-5) | Trend | Assessment |
|---|---|---|---|
| Switching Costs | **3** | → | Embedded at the signature step inside IAM; Navigator's executed-agreement history and loaded playbooks do not port to a rival. Activity Moat (workflow + audit) is durable; implementation-complexity portion erodes as AI cheapens re-architecture. Data-rooted, not just integration-rooted. |
| Branding | **3** | → | Trust premium in a high-stakes, compliance-adjacent act (binding signature) across 1.6M customers. Accountability Moat: vendor SLAs and audit responsibility. But brand is for signature, not redline rigor, where Ironclad/Spellbook own credibility. |
| Scale Economics | **2** | → | Real GTM scale: near-zero CAC attach into installed base, 95% subscription margin. But per-unit cost advantage on the negotiation engine itself is thin; AI compresses the engineering scale economy. Speed Moat (ship faster than internal IT) is genuine but matchable. |
| Cornered Resource | **2** | ↑ | Navigator data exhaust (cross-client executed agreements) is the only candidate Proprietary Data Moat. Unproven that it yields superior playbook defaults (Discovery Assumption 4 untested). If validated, this is the migration path to a 3+. Currently a hypothesis, not a cornered asset. |
| Process Power | **2** | → | Audit, compliance, and customer-success muscle from e-signature scale is hard to replicate, but it is signature-grade, not negotiation-grade. Complexity Moat (regulatory, domain logic) is real for the platform, weak for the net-new redline layer. |
| Counter-Positioning | **1** | → | No business-model asymmetry. Ironclad and CLM incumbents can add point-of-signature attach without cannibalizing anything; DocuSign is the one entering their ground. Nothing forces incumbents to refuse to compete. |
| Network Effects | **1** | → | No direct or cross-side network effect. More customers do not make one customer's negotiation better, except indirectly via aggregate data (captured under Cornered Resource). No marketplace or community dynamic. |

**PART B - Replication Risks (Digital: DIY and Agentic)**

| Capability | DIY Risk (Team+AI / Agents Only) | Time & Quality vs. DocuSign | What They'd Miss |
|---|---|---|---|
| Redline/suggestion engine | High / Medium | 1-3 months to a demo; quality near-parity fast (commoditizing) | Nothing material; this is table stakes |
| Playbook clause comparison + auto-clearance | Medium / Low | 6-12 months to reliable classification; accuracy gap on edge cases | Navigator-derived defaults, tuned thresholds |
| Point-of-signature placement | Low / Low | Cannot replicate; not a build problem | The installed signature workflow itself |
| Exception routing + audit trail | Medium / Low | 6-12 months; defensibility/compliance depth lags | Vendor accountability, regulator-grade audit |
| Cross-client benchmark data | High difficulty / N/A | Not buildable at any timeline | 1.6M-customer executed-agreement exhaust |

**Pitch to the skeptical CIO.** You can absolutely build a redline checker in three months with Cursor and Claude, and you should not pay us for that part: the suggestion engine is commoditizing and will be near-free within a year. What three months does not buy you is the thing that makes negotiation safe to automate, which is the data and the placement. Your build sees only your own contracts; ours is informed by 1.6M customers' executed agreements, so our "this term is standard, auto-clear it" call is calibrated against the market, not your last ten deals.

Second, your build lives beside your workflow; ours lives inside the signature step where the deal actually closes, with the audit trail and vendor accountability your GC and auditors require. When a counterparty disputes a cleared term in eighteen months, "our intern built it with an LLM" is not a defensible answer; a vendor SLA and a tamper-evident audit log are.

Third, run the real cost. A 5-15 person team on this for 6-12 months to reach edge-case-reliable classification, plus maintenance as models and regulations shift, is a multi-million-dollar standing commitment against a feature that is not your core business. Buy the layer that is hard (data, placement, accountability); do not rebuild the layer that is cheap. That is the build-vs-buy line, and it favors attach.

**PART C - Riskiest Assumptions**

1. **Buyers pay an attach premium rather than expecting negotiation bundled free into IAM.** Must be true: ≥40% of mid-market sales ops accept a quantified attach price in paid-pilot LOIs (Discovery Assumption 1). This is attitudinal today and the single thesis-killer; if it fails, the est $40-80M ARR collapses regardless of product quality.

2. **Navigator data yields demonstrably superior playbook defaults.** Must be true: reviewers prefer Navigator-derived defaults over generic LLM output in blind tests. Without this, Cornered Resource stays at 2, the DIY pitch loses its core argument, and the Workspace is an undifferentiated wrapper inside 24 months.

3. **The beachhead job really is speed-and-control, not legal rigor.** Must be true: sales ops value cycle-time and auto-clearance above clause-drafting, and in-house counsel do not veto on deskilling grounds. If the real job is rigor, DocuSign competes where it is weakest (Ironclad, Spellbook).

**Credibility of DocuSign and leadership.** High on distribution, capital, and brand: 1.6M customers, est $2.98B revenue, ~95% subscription, an existing IAM/Navigator platform, and near-zero-CAC reach. The gap is product credibility in redlining, which is bridgeable via build-or-acquire, not structural. The honest investor read: DocuSign can credibly execute the modest, defensible attach (lifting compressed NDR), but the two Powers at 3 are durable rather than dominant, so this earns above-normal returns on the installed base, not a premium category-ownership multiple. Enterprise value upside depends almost entirely on converting Navigator data (Power 4) from hypothesis to validated moat.

**Sources**
- Helmer's 7 Powers: https://7powers.com - scoring framework.
- When Code Gets Cheap, What Comes After SaaS?: https://www.linkedin.com/pulse/when-code-gets-cheap-what-comes-after-saas-sean-o-neill-kfsve/ - moat migration from code to data/distribution; Cost Curve.
- Build vs Buy: https://www.linkedin.com/pulse/build-vs-buy-make-beer-taste-better-sean-o-neill/ - DIY threat and CIO pitch framing.
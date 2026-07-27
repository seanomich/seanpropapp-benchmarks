Hamilton Helmer's 7 Powers is a strategic model identifying the seven sources of durable competitive advantage that let a business sustain above-normal returns over time (see [7 Powers](https://7powers.com/)).

**Overall defensibility read.** The combined entity has two Powers at 3 or above today: Switching Costs (the cross-functional installed footprint plus guide-content and flag-lifecycle embedment) and an emerging Cornered Resource (the exposure-to-outcome data model and, prospectively, cross-customer benchmarks). Both are conditional: Switching Costs are real now but compressing as the flag plane commoditizes, and the Cornered Resource does not yet exist because the reconciled data model and benchmark dataset are unbuilt (Gap Analysis: XL effort, v3). Everything else sits at 1-2. This is a defensible-but-not-yet-durable posture: enough to sustain a premium in the installed base, not enough to resist Statsig and Amplitude attacking the same loop at lower price.

| Power | Score (1-5) | Trend | Assessment |
|---|---|---|---|
| Switching Costs | **3** | ↓ | Pendo guides, instrumentation, and LD SDKs embed in CI/CD and product workflows; cross-functional footprint across eng+product+CS raises rip-out cost. But data-rooted lock-in is partial; flag plane and dashboards are AI/OSS-replaceable in 12–24mo, eroding the durable share. |
| Cornered Resource | **3** | ↑ | The integrated exposure-to-outcome data model and proprietary cross-customer benchmarks could become un-rebuildable. Trend up because the asset compounds with usage, but unearned today: reconciled pipeline and benchmark dataset are unbuilt (Gap Analysis). Score is prospective, not current. |
| Process Power | **2** | → | Enterprise governance (SOC2 Type II, RBAC, residency, audited stats engine) is operationally hard and persists despite cheap code. But these are table-stakes, not distinctive operational capability competitors cannot match. Holds value as code cheapens; not yet a structural edge. |
| Branding | **2** | → | Pendo and LaunchDarkly carry category recognition with product and engineering buyers respectively. No evidence of a trust premium that commands pricing power against Statsig. "Bet your roadmap on this verdict" trust is the aspiration, not a proven brand asset. |
| Scale Economics | **2** | → | Combined ARR est $330M+ gives modest GTM and data-collection scale, enabling benchmarks. But engineering scale economies are eroding as AI compresses dev cost (Value Stack, Code Cost Curve); no structural cost-to-serve advantage rivals cannot match. |
| Network Effects | **1** | → | No marketplace or direct cross-user effect. Only indirect benefit: more customers improve benchmark datasets, which routes to Cornered Resource, not true network effects. A user's value does not rise because another org adopts the platform. |
| Counter-Positioning | **1** | → | No business model incumbents cannot copy without cannibalization. Statsig and Amplitude are converging on the same combined loop from the analytics side; the bundle is something incumbents can and are adopting, not a model they must refuse. |

**Moat-type mapping.** Proprietary Data Moat and Complexity Moat (domain edge cases in attribution) sit under Cornered Resource. Activity Moat (workflow integrations, guide content) sits under Switching Costs. Accountability Moat (vendor SLAs, governance, regulatory responsibility) and Speed Moat (shipping faster than internal IT) sit under Process Power.

**Part B - DIY and Agentic Risks (Digital value chain)**

| Capability | DIY Risk (Team+AI / Agents Only) | Time & Quality vs. Pendo | What They'd Miss |
|---|---|---|---|
| Feature flag plane | High / Medium | 1–3mo, near-parity via OSS (Unleash, Flagsmith) + GenAI glue | Governed lifecycle, audit at enterprise scale |
| Product analytics/dashboards | Medium / Medium | 3–6mo, adequate not best-in-class | Mature event model, DAP guidance layer |
| Trusted experimentation engine | Low / Low | 12–24mo, fragile stats, disputed verdicts | Auditable, reconciled, decision-grade rigor |
| Closed exposure-to-outcome loop | Low / Low | 18–36mo + ongoing maintenance burden | Single reconciled data model, benchmarks |

**Pitch to the skeptical CIO.** Your team can absolutely wire OSS flags to a warehouse and stand up dashboards in a quarter; that part is commoditizing and I will not pretend otherwise. What you cannot build in three months is a reconciled, auditable stats engine that ties a specific flag exposure to a retention number your CFO will sign off on, without a person manually stitching three tools every time someone asks a question. That reconciliation problem is where homegrown stacks quietly fail: the verdicts drift, attribution gets disputed, and the platform team owns it forever.

The second thing you would be buying is what you do not have to maintain. A DIY loop is not a one-time build; it is a standing 5-15 person liability that grows as your product surface grows. Every SDK upgrade, every governance requirement, every data-residency rule becomes your roadmap, not ours.

The third is the benchmark asset. Over time the platform learns what good release-to-retention performance looks like across hundreds of customers; your internal build is blind to everything outside your own walls. You are paying not for code, which is getting cheap, but for trusted verdicts and comparative context that code alone cannot produce.

**Part C - Riskiest Assumptions**

**1. A single cross-functional sponsor exists who funds the whole loop and pays a premium.** Must be true: a CTPO or platform team owns both budgets and values the integrated loop over OSS flags plus cheap analytics. Today engineering funds LaunchDarkly and product funds Pendo, and the highest-budget persona (VP Eng) is already fully served standalone (JTBD module). If no single owner pulls the deal, attach rates and WTP collapse.

**2. Material Pendo-LaunchDarkly account overlap exists (kill-condition).** Must be true: 25%+ shared accounts so the cross-sell-led $80–130M SOM holds. Thin overlap turns the thesis into a new-logo bet against converging consolidators.

**3. The reconciled data model and benchmark dataset actually get built and become un-rebuildable.** Must be true: the unified exposure-to-outcome pipeline ships by month 18 and benchmarks compound by month 36, before Statsig and Amplitude close the gap. This is the only path from two Powers-at-3 to durable defensibility.

**Leadership credibility.** Both teams are proven category builders with enterprise GTM and est $330M+ combined ARR, which makes the integration feasible. The unproven element is M&A execution under a 24-month clock against well-funded convergent rivals; the thesis is investable only if account-overlap and WTP are validated before capital scales. Absent the benchmark moat, the asset re-rates as "flags plus dashboards" with compressed multiples.

Sources
- Helmer's 7 Powers: https://7powers.com - framework for scoring durable advantage.
- When Code Gets Cheap, What Comes After SaaS? (Sean O'Neill): https://www.linkedin.com/pulse/when-code-gets-cheap-what-comes-after-saas-sean-o-neill-kfsve/ - Code Cost Curve and moat erosion logic.
- Build vs Buy (Sean O'Neill): https://www.linkedin.com/pulse/build-vs-buy-make-beer-taste-better-sean-o-neill/ - DIY threat framing for the CIO pitch.
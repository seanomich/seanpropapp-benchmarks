Hamilton Helmer's 7 Powers is a strategic model identifying the seven sources of durable competitive advantage that let a business sustain above-normal returns over time (see [7 Powers](https://7powers.com/)).

**Overall defensibility read (Pendo post-LaunchDarkly).** Two Powers clear the bar of 3 or above today, and both come from LaunchDarkly, not Pendo: **Switching Costs** (feature flags wired into the release pipeline; rip-out risks production rollback) and **Process Power** (edge-delivery reliability and instant rollback at enterprise scale, hard to operate regardless of code cost). The thesis-defining Power, **Cornered Resource** (the pre-joined exposure-to-adoption dataset), scores 1 today because the merged SDK does not yet exist; it is the entire upside and the entire risk. So the honest answer: this is a moderately defensible business resting on the target's embeddedness, with a credible but unbuilt path to a third, stronger Power.

| Power | Score (1-5) | Trend | Assessment |
|---|---|---|---|
| Switching Costs | **3** | → | LaunchDarkly embeds in the release pipeline; flags gate production rollback, so removal carries operational risk (JTBD, Value Stack). Pendo analytics adds moderate workflow lock-in. Durable where rooted in release dependency; eroding where rooted in implementation glue AI now cheapens. |
| Process Power | **3** | → | Edge-delivery reliability and instant rollback at enterprise scale are operational capabilities competitors cannot copy by cheap code alone (Competitive Landscape). Enterprise audit/governance reinforces. Stable, not strengthening; OSS and Statsig narrow the gap on commodity flag serving. |
| Branding | **2** | → | LaunchDarkly is a trusted name among engineers; Pendo is credible in product analytics. Real but not pricing power of a regulated-domain brand; buyers still cross-shop on price (CFO/procurement wedge). No 2-3x premium. |
| Counter-Positioning | **2** | ↑ | Unified "ship-to-measure" loop is a position Amplitude (no flags) and standalone LaunchDarkly (no analytics) cannot easily match. But Statsig already fuses flags+analytics+experimentation, so this is not a model incumbents structurally cannot adopt. |
| Scale Economics | **2** | → | GTM and cost-to-serve leverage from a larger combined base, but engineering scale economies are eroding as AI compresses development cost (Value Stack). No infrastructure cost advantage rivals cannot match. Data-scale advantage is potential, not realized. |
| Network Effects | **2** | ↑ | Cross-client benchmarks are the only candidate; product analytics has weak inherent network effects. Value compounds with longitudinal data volume if the unified dataset ships, but no marketplace or direct user-to-user effect exists today. |
| Cornered Resource | **1** | ↑ | The proprietary longitudinal pre-joined exposure-to-adoption dataset (the moat thesis) does not yet exist; merged SDK is unbuilt (Gap Analysis). Scores 1 today. If built and adopted as default release instrumentation, this becomes the one durable 3-4 Power. |

Moat-type mapping: **Activity Moat** (integrations, release-pipeline embedding) sits under Switching Costs; **Speed/Accountability Moats** (SLAs, edge reliability, audit responsibility) under Process Power; **Complexity Moat** (enterprise governance) splits Process Power/Switching Costs; **Proprietary Data Moat** (cross-client benchmarks, pre-joined dataset) under Cornered Resource and Network Effects.

**PART B - DIY and Agentic Replication Risks (Digital)**

| Capability | DIY Risk (Team+AI / Agents Only) | Time & Quality vs. Pendo | What They'd Miss |
|---|---|---|---|
| Feature flag serving + rollout | Med / Med | 3-6mo to functional; quality below LD at scale | Edge-delivery reliability, instant global rollback under load |
| Product analytics + dashboards | Med / Low-Med | 6-12mo; usable, not Pendo-deep | Mature instrumentation, guidance, longitudinal corpus |
| Exposure-to-adoption join (the moat) | Med-High / Low | 12-24mo to brittle parity; warehouse joins, not real-time | Pre-joined sub-hour truth, identity reconciliation, longitudinal dataset |
| Enterprise governance/audit | High / Low | 18-36mo | SOC 2-grade access logging at edge scale, compliance posture |

Pitch to the skeptical CIO ("build it in 3 months with Cursor and Claude"): You can absolutely build flag serving and a dashboard in a quarter; that part is now cheap and getting cheaper. What you cannot build in three months is the operational fabric: globally consistent flag evaluation that fails safe and rolls back instantly under production load. That reliability is earned over years, and the cost of getting it wrong is a customer-facing outage, not a sprint slip.

The harder problem is the join. Your team can wire LaunchDarkly events to Snowflake and dbt to Pendo, but you will be maintaining a brittle glue service, reconciling identity across two event models, and waiting on overnight batch jobs for answers we return in hours. That is exactly the DIY workaround our ICP is trying to delete (Gap Analysis). You would be funding an internal data-engineering team in perpetuity to approximate a product we ship and improve continuously.

Finally, accountability. When a release corrupts adoption metrics or an audit asks who saw which flag when, a vendor SLA and SOC 2 posture answer that. Your homegrown stack makes your team the regulatory responsibility. The right build-vs-buy question is not "can we replicate the features" but "is undifferentiated release plumbing the best use of five-to-fifteen of your scarcest engineers for two years" (O'Neill, Build vs Buy).

**PART C - Riskiest Assumptions**

1. **The merged SDK genuinely unifies flag + event model.** Must be true: one SDK becomes the default release path emitting both, deleting customer glue. If shallow, the deal collapses to cross-sell at point-tool multiples, not a platform re-rate. This is the load-bearing assumption across every prior module.

2. **Two buyer wallets bridge into one decision (or CFO forces the bundle).** Must be true: a single budget owner emerges, or renewal-driven procurement consolidation mandates it. If budgets stay siloed (the likely default), SAM compresses to Pendo's reach and the Cornered Resource never accumulates because adoption stalls.

3. **Statsig (OpenAI-backed) does not commoditize the joined offering before the dataset compounds.** Must be true: enterprises pay a premium for governance plus pre-joined longitudinal truth that Statsig's aggressive usage pricing does not match within 24 months.

**Credibility of Pendo/leadership.** Moderate. Pendo (~$2.6B last private mark, 2021) has product depth and a real analytics beachhead, and LaunchDarkly brings the two genuine Powers. But the plan's value hinges on a hard, unbuilt data-integration feat (Effort XL) against a faster, better-capitalized rival, with no validated buyer bridge. Execution and a paid integration pilot proving the dataset, before close, separate a premium platform exit from a compressed point-tool outcome.

Sources:
- [Helmer's 7 Powers](https://7powers.com/) - framework for scoring durable competitive advantage
- [Build vs Buy: Make Beer Taste Better](https://www.linkedin.com/pulse/build-vs-buy-make-beer-taste-better-sean-o-neill/) - DIY threat and capital-allocation framing for the CIO pitch
- [When Code Gets Cheap, What Comes After SaaS?](https://www.linkedin.com/pulse/when-code-gets-cheap-what-comes-after-saas-sean-o-neill-kfsve/) - Code Cost Curve eroding engineering scale economies and switching costs
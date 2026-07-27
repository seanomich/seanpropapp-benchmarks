The Hamilton Helmer 7 Powers framework is a strategic model identifying the seven sources of durable competitive advantage that enable a business to sustain above-normal returns over time (see [7 Powers](https://7powers.com/)).

**PART A - Helmer's 7 Powers Assessment**

**Overall defensibility read:** Cursor has one Power at 3 or above today: Switching Costs (3), rooted in team standardization, multi-repo embedding, and daily senior-engineer habit (DAU evidence, est $1B run-rate). Everything else sits at 1-2. This is a thin but real moat: enough to defend the installed base near-term, but not yet enough to resist Microsoft bundling below and Anthropic/OpenAI verticalizing downward. The thesis lives or dies on converting roadmap assets (on-prem/sovereign, owned models, governance depth) into a second durable Power before the editor advantage commoditizes.

| Power | Score (1-5) | Trend | Assessment |
|---|---|---|---|
| Switching Costs | **3** | → | Strongest power. Activity moat: org standardization, SSO/policy, multi-repo workflows, daily habit (high DAU). But individual-editor switching is ~one week (JTBD); team/governance lock-in is the durable layer and still shallow. Code Cost Curve makes rearchitecture cheaper, capping upside. |
| Counter-Positioning | **2** | ↑ | The genuine counter-position (on-prem/sovereign that providers structurally cannot serve without cannibalizing inference) is roadmap, not shipped. Microsoft can match the governed-platform play; only the air-gapped beachhead (est $2-3B) is hard for providers to copy. Trend up if on-prem ships. |
| Cornered Resource | **2** | ↑ | Proprietary data moat is nascent: Composer/tab/edit-prediction trained on real usage telemetry. Not yet frontier-quality or exclusive. No regulatory licenses or locked partnerships. Strengthens only if owned models reach parity and break per-call provider passthrough. |
| Branding | **2** | ↑ | Genuine developer mindshare ("engineers fight to use it") fuels viral PLG. But no pricing premium (priced ~$20) and zero compliance-trust premium versus Microsoft/GitHub. Brand among devs is real; brand a CISO bets on is absent. |
| Scale Economics | **2** | → | Engineering scale economies eroding as AI compresses build cost. Cursor buys inference (cost passthrough, no upstream cost advantage). Modest GTM/data scale from run-rate, but no per-unit cost edge competitors cannot match. Margin, not scale, is the swing variable. |
| Network Effects | **2** | → | No marketplace or cross-client liquidity. Only a weak telemetry flywheel (usage improving owned models) and community/word-of-mouth. Value does not yet rise materially with each added customer in a way competitors cannot replicate. |
| Process Power | **1** | → | No distinctive, hard-to-replicate operational capability. Enterprise CS, audit/certification (SOC 2 in place; FedRAMP, sovereign cert are roadmap), and accountability/SLA infrastructure are immature versus incumbents. Complexity and accountability moats are aspirational, not operational. |

**PART B - Replication Risks (Digital: DIY and Agentic)**

| Capability | DIY Risk (Team+AI / Agents) | Time & Quality vs. Cursor | What They'd Miss |
|---|---|---|---|
| AI authoring / multi-file edit | High / Med | 3-6mo to "good enough" via CLIs+MCP; quality below tuned editor UX | Edit-prediction latency, polished UX, retention |
| Agentic execution in CI | Med-High / Med | 6-12mo; provider CLIs give parity fast | Governed, reviewable agent actions |
| Team governance / SSO / policy | Med / Low | 12-24mo; tedious, not core competence | Audit depth, standardization, maintenance |
| On-prem / sovereign deployment | High / Low | 18-36mo; cert burden severe | Compliance accountability, vendor SLA |
| Owned models / margin control | High / Low | Not feasible DIY | Frontier quality without passthrough |

**Pitch to the skeptical CIO:** You can wire Cursor and Claude into a working harness in three months. You cannot, in three months, build the governance, audit trail, and policy layer that lets your security team sign off on agents touching production source, then maintain it as five model providers change APIs quarterly. The build is the cheap part; the ownership is the expensive part, and it is not your team's core mission.

What you are buying is not code generation, which is racing toward free. You are buying a governed control plane: every human and agent action logged, policy-bound, and reviewable, with on-prem deployment so source never leaves your boundary. That is the layer model providers structurally cannot offer without cannibalizing their own inference business, and the layer your CIO peers are being asked to defend to their boards.

Run the math on cost-per-feature and audit-readiness, not cost-per-seat. A DIY harness owned by two senior engineers is a hidden liability the day they leave. Our subscription converts that into a vendor with accountability, SLAs, and a roadmap you do not staff. If governance turns out worthless to you, you are right to build it yourself, and that is exactly the assumption we are both testing.

**PART C - Riskiest Assumptions**

1. **Governance/on-prem willingness-to-pay is independent of model quality.** Must be true: regulated buyers pay premium ACV ($250K+) for sovereignty even when frontier code-gen is near-free, and choose Cursor over the Microsoft/GitHub bundle. If false, value reprices from infrastructure multiple to commoditizing-app multiple. Highest-stakes, weakest-evidence (on-prem unshipped; SAY/DO risk).

2. **Cursor can reduce frontier-model dependence at viable gross margin.** Must be true: owned models reach usable parity and break per-call passthrough, protecting margin (the decisive unknown). If false, Cursor stays a price-taker downstream of its own competitors.

3. **Switching costs deepen faster than the editor commoditizes.** Must be true: team standardization and multi-repo lock-in harden before Copilot bundling and provider CLIs erode the authoring advantage (12-24mo window).

**Leadership credibility:** Strong execution evidence (est $1B run-rate in under three years, genuine developer love, fastest-growing in category) signals a team that ships and distributes. But the required pivot is qualitatively harder than what built that run-rate: model training, hardened sovereign infrastructure, and enterprise compliance are different muscles from editor craft, and demand capital while antagonizing suppliers (Anthropic, OpenAI, Google). Credible to defend the base; unproven on the platform-of-record bet that justifies a premium exit. Confidence: moderate, gated on financial diligence (verified gross margin, enterprise NRR).

Sources
- [Helmer's 7 Powers](https://7powers.com/) - scoring framework and calibration anchors.
- [When Code Gets Cheap, What Comes After SaaS? (Sean O'Neill)](https://www.linkedin.com/pulse/when-code-gets-cheap-what-comes-after-saas-sean-o-neill-kfsve/) - Code Cost Curve and value-beyond-free-code logic.
- [Build vs Buy (Sean O'Neill)](https://www.linkedin.com/pulse/build-vs-buy-make-beer-taste-better-sean-o-neill/) - DIY threat and buy-the-workflow framing for the CIO pitch.
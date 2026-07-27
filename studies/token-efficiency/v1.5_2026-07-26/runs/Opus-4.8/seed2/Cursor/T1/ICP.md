**ICP Definition**

**Target organization:** Software-producing companies with 20–2,000 engineers: venture-backed startups, scale-ups, and digitally-native mid-market firms in NA, Western Europe, and dev-dense Asia (India, parts of APAC). Maturity sweet spot: past product-market fit, scaling headcount, already standardized on VS Code or a fork, and treating engineering velocity as a board-level metric. Weakest fit: JetBrains-locked shops, air-gapped/regulated on-prem environments, and non-coding citizen-dev teams (per Prompt 2 out-of-scope).

**Trigger events:** (1) Aggressive hiring or roadmap pressure where output-per-engineer becomes a CFO conversation; (2) an existing Copilot contract up for renewal with disappointing usage; (3) a frontier-model release that visibly widens the assist-to-autonomous gap; (4) a competitor shipping faster, framed as an AI-tooling deficit.

**Budget holder:** VP Engineering / Head of Platform for team buys; CTO and CISO jointly for enterprise expansion (security review is the gate, not the spark). This is a buying-office adjacency to GitHub/Copilot: same budget line, which is both Cursor's entry path and its exposure to Microsoft enterprise-agreement bundling (Prompt 1 core tension).

**Personas Table**

| Persona (Role, Buy Influence) | Key Jobs & Pain Points | Cursor Fit (1–5) |
|---|---|---|
| CTO / VP Eng (Buying Office, H) | Raise output-per-engineer without headcount; justify spend to CFO; avoid lock-in regret. Pain: proving ROI vs Copilot incumbency. | 4 - owns the largest mid-market/enterprise spend pool (est $3.5–8B); ROI story is real but contested. |
| CISO / Security & Compliance (Buying Office, H veto) | Gate enterprise rollout: code exfiltration, model data handling, audit. Pain: third-party model dependency, governance. | 3 - decisive gatekeeper but a blocker, not a champion; enterprise readiness still maturing. |
| Senior/Staff Engineer (Key User, M) | Daily multi-file edits, refactors, codebase-aware flow. Pain: context loss, latency, model variance. | 5 - core product value; strongest revealed-preference adoption signal driving bottoms-up land. |
| Junior/Mid Engineer (Key User, L) | Ship features faster, learn codebase, autocomplete. Pain: trust in agent output, review burden. | 4 - high-volume seats and prosumer funnel; low individual influence but expansion fuel. |
| Eng Manager / Platform Lead (Key User + budget proxy, M) | Standardize tooling, measure velocity, manage seats. Pain: usage-based cost unpredictability. | 4 - converts individual adoption into team contracts (land-and-expand pivot). |
| Agentic Tool Builder / Integration Engineer (Agentic, M, rising) | Wire autonomous agents into CI/CD, internal platforms via API/CLI. Pain: no deep programmatic surface vs Claude Code/Codex CLI. | 2 - real gap today; if Cursor stays IDE-bound while agents move headless, this persona migrates to model-provider CLIs within 12 months. |

The Agentic Tool Builder is the persona to watch: as coding shifts assist-to-autonomous (Prompt 2), buyers increasingly want an agent platform, not an editor. Cursor's IDE-centric surface is a structural risk here.

**Who Are We Missing?**

Our hypothesis over-indexes on the individual developer as the unit of value. Three blind spots: (1) the CISO can veto enterprise deals regardless of developer love, gating the durable revenue Prompt 2 depends on; (2) procurement/IT bundling Copilot into existing Microsoft agreements removes Cursor from consideration before evaluation; (3) the headless-agent buyer (DevOps/platform teams orchestrating autonomous coding) may never want an IDE at all. If autonomous coding wins, the editor persona we are built for shrinks in strategic weight.

Sources
- TAM segments and GTM sequencing: prior modules (Market Sizing & TAM; Initial Framing).
- Jobs To Be Done: https://hbr.org/2016/09/know-your-customers-jobs-to-be-done - persona jobs/pains framing.
- When Code Gets Cheap, What Comes After SaaS?: https://www.linkedin.com/pulse/when-code-gets-cheap-what-comes-after-saas-sean-o-neill-kfsve/ - assist-to-autonomous shift informing the Agentic Tool Builder persona.
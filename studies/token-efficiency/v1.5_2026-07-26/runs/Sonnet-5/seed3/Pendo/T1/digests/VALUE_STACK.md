## DIGEST: Value Stack

**Value Chain (today, pre-LD-at-scale)** — 7 layers:
- End Customer: SaaS PM/Eng orgs, ~$50K-200K/yr combined spend
- Internal IT/DIY: no revenue, but eng-hour opportunity cost; top migration trigger (ICP module)
- SIs/Prof Services: ~$50-100M industry-wide, integration-only
- Focused Apps (AI-native): Statsig, PostHog — fast-growing, underpricing incumbents
- System of Record (partial, split): LaunchDarkly = flag state; Pendo = adoption data — NOT one SoR
- Commodity/Horizontal: AWS AppConfig, Azure App Config — near-zero marginal cost
- Foundation Models: Copilot, Claude Code — shrink DIY build cost

**Pendo's position**: currently Focused Application (no flagging); combined w/ LaunchDarkly = Commodity App SaaS + thin reporting layer, NOT the unified SoR/Context goal (per Positioning/Future Press Release/Gap Analysis).

**Code Cost Curve**: cost of equivalent code halves ~every 12 months (source: "When Code Gets Cheap" essay).
- Cheaper: basic flag SDKs, toggles, targeting rules, A/B engines, join scripts (DIY replication risk rated Medium-High, 1-3yr — Competitive Landscape module)
- More valuable: enterprise SOC2-grade flag infra (LD's moat), cross-client benchmarks, proprietary feature-outcome ledger, audit governance, PM/Eng trust (JTBD: neither vendor owns this)

**Deadlines/Decisions**:
- 18 months: must ship unified schema or cede "unified" positioning to Statsig/PostHog (Competitive Landscape hard deadline)
- 12 months: further pricing compression on basic flagging
- 36 months: margin erosion for both standalone products absent data/governance moat

**Winners**: fused LD-compliance + Pendo-benchmark ledger; Statsig/PostHog (near-term regardless). **Losers**: DIY teams, single-function point solutions, Optimizely.

**Judgment**: Pendo sits closer to loser trajectory — two stitched SKUs read as customer-count roll-up, not platform (ceiling-case caveat, Future Press Release). Winning requires: ship unified schema in 18mo, win CTO/Eng felt-need battle (JTBD's largest deal risk), build proprietary outcome ledger before replication.

**Jevons Paradox** (cited): cheaper resource → higher total consumption, uneven surplus capture. Category demand likely grows, but Pendo currently nearer commodity-pressure end — surplus capture requires network-effect ledger + governance unlock + daily-habit status for both PM and Eng.
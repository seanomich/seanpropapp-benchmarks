**MODULE: Competitive Landscape — DIGEST**

**Competitor set (Direct/Adjacent/Emerging):**
- Statsig (Direct/Emerging): natively unified flags+experimentation+analytics; usage-based pricing; weak enterprise governance/SSO, smaller integrations.
- Split/Harness (Direct): flags inside Harness CD suite; per-seat+MAU; weak analytics, feels like line-item.
- Optimizely (Adjacent): experimentation/CMS heritage; enterprise seat+traffic pricing; marketing-led, flagging bolted-on.
- OSS: GrowthBook/Unleash/Flagsmith (Emerging/DIY): free self-hosted core + paid tiers; needs in-house maintenance, minimal analytics.
- Hyperscaler-native: AWS AppConfig/Azure App Configuration (Emerging/DIY): usage-based/bundled; no UX/analytics/targeting depth.
- Amplitude (Adjacent): deep behavioral analytics; usage-based; no native flag layer, experimentation nascent.
- Gainsight PX/WalkMe/Whatfix (Direct, digital adoption): per-seat/MAU; WalkMe acquired by SAP 2024, roadmap now subordinate; no flagging.
- Pendo Row A (current): PM-led mid-market/enterprise; platform+MAU pricing; no owned flag layer, exposed to Statsig.
- Pendo Row B (future, LaunchDarkly realized): combined PM+platform-eng buyer; bundled tiered contract; integration unproven, 12-24mo execution risk, two budgets not one.

**DIY/Agentic threat levels:** GenAI custom dev = Medium (basic toggling, days) but Low for full combined proposition (12-24mo for enterprise targeting/RBAC/audit/analytics correlation, per Code Cost Curve). Autonomous agentic tools = Low-Medium (basic SDK/rollout fast; multi-service consistency/compliance/event schema not yet reliable). Most vulnerable: boolean flags/percentage rollouts (OSS/hyperscaler already replicate — pricing pressure NOW-12mo). Hardest to replicate: cross-client benchmarking data, governance/SSO/compliance, unified event schema. Full replacement horizon: 2-3+ years.

**Judgments/decisions:** Right to win vs point vendors = incumbent analytics+guidance breadth; vs DIY = benchmarking data+governance; vs Statsig/Split = only if one unified SDK, not two billing lines. Biggest gap: Statsig already ships what Pendo is building via M&A (build-vs-buy test). Underserved beachhead: AI-workload/agentic feature-config (LLM prompt/model rollback) — low confidence, labs-stage. Critical must-get-right: unified SDK/API+event schema within 12-24 months.

**Sources:** No live web search; unverified/directional. Pendo/LaunchDarkly private (no filings); Amplitude (AMPL) only public comp, not reviewed live. Cites: "When Code Gets Cheap, What Comes After SaaS?"; "Build vs Buy" (Sean O'Neill, LinkedIn).
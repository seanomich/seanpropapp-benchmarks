**ICP Definition**

Target: mid-to-large enterprise or upper-mid-market digital-native/digitally-transforming company (SaaS, fintech, marketplace), 500-5,000+ employees, running continuous deployment, US/UK-led (matches both companies' English-language enterprise GTM). Ideal accounts already use Pendo or LaunchDarkly individually, since SOM depends on cross-sell into existing bases, not net-new logos.

Trigger events: renewal of either product creating a bundling window; new CPO/CTO consolidating a fragmented product-eng toolchain; a botched feature rollout (bad flag, no usage visibility) creating internal pressure for tied release-and-analytics tooling; a platform-engineering initiative standardizing release infrastructure.

Budget holder: this is the deal's central risk. Pendo sells into the CPO/VP Product budget; LaunchDarkly sells into the VP Engineering/Platform budget. These are typically separate cost centers with separate champions, not one combined "product operations" line. Unless account-mapping shows the same executive controls both, cross-sell requires two sales motions, not one.

**Personas Table**

| Persona (Role, Buy Influence) | Key Jobs & Pain Points | Fit (1-5) |
|---|---|---|
| VP Product / CPO (Buying Office, H) | Owns Pendo renewal/expansion; wants unified visibility from feature flag to adoption outcome; pain: can't see if a flagged release actually drove engagement | 4 - direct budget owner for largest TAM segment ($1.2B); values the combined story if positioned as outcome measurement, not tool consolidation |
| VP Engineering / Head of Platform (Buying Office, H) | Owns LaunchDarkly renewal; wants safe progressive delivery at scale; skeptical of "analytics" vendor owning infra-critical flag tooling | 3 - second-largest segment ($900M) but culturally distinct buyer; risk of resisting a product-org-led acquisition narrative |
| Product Manager (Key User, M) | Ships features via flags, checks Pendo for adoption/NPS; today toggles between two disconnected tools | 5 - highest daily-workflow synergy; strongest case for a genuinely better joint UX |
| Release/Software Engineer (Key User, M) | Manages guarded rollouts, rollback, experimentation config; largely indifferent to Pendo's analytics layer | 3 - workflow fit is real but value is one-directional (flags help PMs more than engineers) |
| Developer / Integration Engineer (Agentic/Integration, M) | Builds CI/CD pipelines against LaunchDarkly's SDK/API; wants stable, fast APIs, not more UI | 3 - integration risk if Pendo's acquisition adds latency or migration friction to a mission-critical API |
| AI/ML Engineer (Agentic/Integration, L) | Manages LLM prompt/model rollout via AI Configs; nascent workflow, low current spend | 2 - real optionality ($400M segment) but low accessibility and unproven willingness to pay today |

The "Agentic Tool Builder" persona (engineers using AI Configs to govern LLM behavior in production) is the most speculative bet on the table. Within 12 months, expect early-adopter interest but not budget-line maturity: this is a 2-3 year adjacency, not a near-term revenue driver, consistent with the TAM module's "low accessibility" rating.

**Who Are We Missing?**

The framing assumes cross-sell is additive; it may instead trigger vendor consolidation *against* Pendo, as CTOs increasingly rationalize toolchains and resist analytics vendors owning release infrastructure. Also missing: procurement/security personas (SOC2, data residency) who gate any infra-adjacent acquisition, and a "skeptical incumbent PM" who already uses Amplitude or Mixpanel alongside LaunchDarkly and sees no reason to switch just because ownership changed.
**ICP Definition**

Target organization: mid-market to enterprise SaaS/software companies (200-2,000 employees, Series C+ or public), North America and Europe, with active product and engineering organizations practicing continuous delivery. This matches the SAM segments from Prompt 2 (mid-market digital-native software and enterprise SaaS being the two largest, most accessible pools).

Trigger events: migration to continuous deployment cadences, a production incident traced to an unflagged release (creates urgency for progressive rollout controls), board-level pressure to ship faster without raising risk, or adoption of product analytics to measure feature-level impact post-launch.

Budget holder: this is the deal's central risk. Pendo's budget typically sits with the VP Product/CPO; LaunchDarkly's budget typically sits with VP Engineering or Platform Engineering. These are frequently different cost centers (Key Assumption 2, Prompt 2), so this is a buying-office adjacency, not a single-budget-holder consolidation. Cross-sell requires dual-thread selling into two functions, not a single expansion motion.

**Personas Table**

| Persona (Role, Buy Influence H/M/L) | Key Jobs & Pain Points | Pendo Fit (1-5) |
|---|---|---|
| VP Product / CPO (Buying Office, H) | Owns product analytics spend; needs to prove feature ROI and retention impact to the board | 5 - existing Pendo buyer relationship |
| VP Engineering / Platform Engineering (Buying Office, H) | Owns flagging/experimentation spend; needs safe rollout and fast incident rollback | 3 - new relationship for Pendo; unproven trust |
| Product Manager (Key User, M) | Wants release impact tied to usage data without switching tools | 4 - direct workflow value if integrated |
| Platform/DevOps Engineer (Key User, M) | Manages flag configs, on-call rollback; LaunchDarkly is embedded in their toolchain | 3 - Pendo adjacency unproven for this user |
| Developer / Integration Engineer (Agentic/Integration, M) | Instruments SDKs/APIs to wire flags and analytics events programmatically | 4 - technical integration is straightforward |
| AI Agent Builder (Agentic/Integration, L-M, emerging) | Needs dynamic feature control and usage telemetry exposed via API for autonomous agents | 3 - real but early; see note below |

Agentic Tool Builder relevance: within 12 months, this persona is emerging but not yet a primary revenue driver. Internal AI agent teams increasingly need runtime feature control (kill switches, gradual rollout) and usage telemetry exposed as machine-readable APIs rather than dashboards. This favors LaunchDarkly's API-first architecture more than Pendo's UI-centric analytics; the combined entity's ability to expose both via a unified API will determine whether this persona becomes material, or whether API-native competitors (Statsig, LaunchDarkly-alternative Unleash) capture it first. Confidence: low; based on directional CI/CD tooling trends, not verified adoption data for this specific persona.

**Who Are We Missing?**

The persona set assumes product and engineering are the only relevant buyers, but security/compliance stakeholders (CISO, risk officers) may be an overlooked buying-office persona in regulated segments, where progressive rollout is pitched as a risk-mitigation control rather than a product tool. Also missing: a "champion capture" risk, if Optimizely, Statsig, or GitLab is already the incumbent flagging vendor with an embedded platform-engineering champion, that relationship may block LaunchDarkly displacement regardless of Pendo's analytics strength. This should be tested with actual account-level buyer mapping, not assumed from org charts.
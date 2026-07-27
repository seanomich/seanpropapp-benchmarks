**VALUE STACK — DIGEST**

**Target Position**
- Combined entity targets: Behavioral Control Plane / System of Record
- Sits above commodity SaaS flagging, below cloud infrastructure
- Mechanism: owning the shared cohort definition object used by both delivery and analytics

**Layer Valuations & Verdicts**
- Cloud Infrastructure (AWS, GCP): $5B+ — Winner
- Foundation Models (OpenAI, Anthropic): $10B+, growing — Winner
- Behavioral Control Plane: $0 today — Winner if shared cohort ships; Loser if siloed
- AI-Native Apps (Statsig, PostHog, Eppo): $100–300M combined ARR, 60–80% growth — Winner (primary displacement threat)
- Commodity Flagging (GrowthBook, Unleash): $200–400M implicit market — Loser
- Vertical SaaS (Optimizely DXP): $200–400M ARR — holds marketing buyer; Loser for engineering buyer
- Systems Integrators: $500M+ billable — Loser
- DIY/Internal IT: $500M+ implicit budget — Winner short-term; Loser if behavioral data compounds
- ICP (VP Eng, VP Product): $20K–$250K ACV — Winner if closed-loop delivers; price-elastic if not

**Explicit Decisions**
- Acquisition = vertical integration to create shared cohort data model powering delivery + measurement
- Pendo today: Focused Application tier — useful, not irreplaceable
- LaunchDarkly today: Horizontal Platform tier — no behavioral feedback layer
- Neither holds System of Record status independently

**Binding Constraints**
- 12 months: entry-level flagging faces meaningful pricing compression (PostHog/GrowthBook free-tier expansion)
- 24 months: without shared cohort as first-class primitive, combined entity reprices at commodity SaaS multiples — **24-month window is the binding constraint on valuation thesis**
- Execution risk: shared cohort must ship before Statsig replicates at lower price

**What Stays Valuable (not replicable by Code Cost Curve)**
- Sub-10ms relay proxy + SOC 2 audit trail; 60+ SDKs maintained across language versions; cross-client experimentation benchmarks; shared cohort object eliminating schema-drift; statistical validity guarantees

**Evidence**
- Amplitude NRR: 119% (2022) → 107% (FY2024) — confirmed standalone analytics pricing pressure

**Jevons Judgment**
- Rising experiment volume = deepening lock-in **only if** shared cohort becomes authoritative record; otherwise volume flows to Statsig/PostHog
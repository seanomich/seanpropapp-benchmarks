**MODULE DIGEST: Unit Economics**

**ICP & value**
- ICP account: 200–5,000 FTE, est $40–200K/yr spend.
- Two value pools: (1) incident avoidance est $100K–1M+ per avoided major incident; (2) cycle-time compression sprint→hours.
- Durable value = governed loop tying *what shipped* to *what users did*; NOT the experimentation layer (commoditizing). Value estimates, not validated WTP.

**Cost to serve (indicative, unverified)**
- Drivers: (1) cloud/edge SDK delivery (largest variable cost, must never degrade); (2) Pendo event analytics (per-MAU/event-volume); (3) CS/onboarding (dual-buyer); (4) R&D (SDKs, APIs, Terraform, connector); (5) third-party (egress, observability, security).
- Best-in-class infra SaaS gross margin 75–85%; high-MAU analytics compresses margin. Requires diligence.

**Pricing DECISIONS**
- Model: two-part "Platform + Outcome" — annual platform fee tiered by company-size band + metered usage on MAU (Pendo) and flag evaluations/connected services (LaunchDarkly), volume discounts. No seat pricing.
- Bundle connector + audit/governance + SDK reliability SLA into platform fee.
- Positioning: **premium-to-parity on governed platform, never premium on flags alone.** Concede commodity-flag fight (direct to OpenFeature). Don't price experimentation wedge as standalone premium. Avoid SMB long tail below price floor.

**Scenario (Year 1 incremental ARR, base case = planning number)**
- Conservative ACV $80K → $0.8M/$2.0M/$4.0M (10/25/50 cust)
- Base ACV $150K → $1.5M/$3.75M/$7.5M
- Optimistic ACV $300K → $3.0M/$7.5M/$15.0M
- Incremental cross-sell only; total combined ARR base est $300M+. Optimistic needs unproven consolidated CPTO budget.

**Migration DECISIONS**
- Transition at renewal (not mid-term), revenue-neutral-or-better reframe. Grandfather legacy seat terms 12–18 months. Lead with highest-overlap dual-tool accounts. Avoid LaunchDarkly developer-base pricing shock = #1 value-destruction risk. Sequence cross-sell after zero acquired-base churn shown.
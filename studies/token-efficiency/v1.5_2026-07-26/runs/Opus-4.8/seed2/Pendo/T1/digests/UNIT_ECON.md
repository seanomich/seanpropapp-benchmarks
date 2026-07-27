# DIGEST: Unit Economics

**Value Creation**
- Core value = auto-joined release-to-adoption dataset (which release → which user → adoption + feedback). This is the wedge pricing must monetize.
- DIY cost today: up to 3 days/sprint Eng-Product coordination.
- ICP 200–5,000 employees; est 20 product/eng FTEs, est $150K loaded cost, est 24 sprints/yr → ~$250–500K/yr recovered labor.
- Adoption upside: 71% hit 30-day target vs est 50% baseline. Value = decision quality + R&D ROI, not seats.

**Cost to Serve**
- Target gross margin 75–82% (B2B/Digital SaaS).
- Largest variable cost: cloud infra/SDK delivery (flag eval, MAU ingestion), usage-correlated.
- Biggest estimate swing: join on existing pipelines (marginal) vs new dedicated layer (COGS step-change).

**Pricing Mechanic (DECISION)**
- Two-part model anchored on joined dataset, NOT seats: (1) Platform base fee tiered by company size/release velocity; (2) value-metered layer on tracked releases + adoption events joined, MAU/contexts folded in.
- DO NOT meter flag CRUD or basic dashboards (OSS Unleash/Flagsmith commoditize within 12 months) — give commodity layer away, charge for governed join.

**Pricing Comparison / Positioning**
- LaunchDarkly enterprise est $50–150K+ (MAU/contexts); Pendo est $20–60K+ (MAU tiers); Statsig undercuts; OSS ~zero.
- Combined ICP deal range est $40–400K/yr.
- Positioning: premium on join + governance; parity-to-penetration on flag/analytics primitives to neutralize Statsig/OSS.

**Scenario Analysis** (Yr1 net-new cross-sell ARR, incremental NOT combined rev est $350–500M)
- Conservative $40K/deal: 10→$0.4M, 25→$1.0M, 50→$2.0M (attach <15%, "two point tools")
- Base $90K (attach 15–20%): $0.9M/$2.25M/$4.5M
- Optimistic $180K (attach >25%): $1.8M/$4.5M/$9.0M
- Cross-sell must clear 15–20% attach gate. SOM $150–250M net new over 24 months → base-optimistic across >>50 accounts.

**Migration (DECISION — overlay, not rip-and-replace)**
1. Grandfather existing seat/MAU contracts; add platform fee at renewal, not mid-term.
2. Promotional bundle for co-customers to prove attach before list pricing.
3. Price floors: metered layer ≥ sum of two standalone contracts (no down-sell).
4. Decliners keep both standalone subscriptions (revenue fallback).
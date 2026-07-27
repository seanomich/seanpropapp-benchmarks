**DIGEST — Unit Economics**

**Value driver**: Unified layer sells decision quality, not labor savings. Manual join savings: 20-30 features/qtr × 1-2 analyst-days = 40-80 hrs/qtr saved ≈ $4,000-8,000 (at $100-150/hr) — small vs $50K-150K enterprise contract. Larger value = avoided investment in underperforming features (unvalidated hypothesis, no signed contracts).

**Cost to serve** (indicative/public info only): incremental ETL join (LaunchDarkly flags↔Pendo keys), not core rebuild — consistent with "connected not unified schema" v1 decision. Costs: (1) pipeline build+maintenance; (2) dedicated onboarding specialist, first 90 days/account; (3) billing/CRM connectors deferred to v2; (4) shared SOC 2/access-control = separate larger L-effort cost, NOT included. Assumes no schema rearchitecture/new compliance cert in yr1.

**Pricing mechanic**: Keep LaunchDarkly (seat) and Pendo (MAU tier) pricing unchanged. Unified layer = separate metered add-on, priced per "feature actively linked to an outcome in ledger" (not per seat).

**Pricing posture**: Incumbents (LaunchDarkly, Optimizely, Split/Harness) = opaque negotiated $50K-150K+. Statsig/PostHog undercut via usage-based + free tiers. Recommend penetration pricing at launch (flat/usage-capped), shift to value-based premium once retention data exists — avoids "PM tax" objection.

**Scenarios (add-on ARR only, excludes base-product cross-sell)**:
- Conservative: $5K avg → $50K(10) / $125K(25) / $250K(50)
- Base: $12K avg → $120K(10) / $300K(25) / $600K(50)
- Optimistic: $25K avg → $250K(10) / $625K(25) / $1.25M(50)
(Separate from $40-60M SOM base-product figure.)

**Migration path**: No existing contract changes at renewal; unified layer opt-in, separately priced ≥12-18 months — avoids revenue cliff, matches Future Press Release decision #2 and Moat Deep Dive anti-bundling recommendation.

**Open questions**: real LD/Pendo tier pricing & discounts; actual ETL infra cost; renewal switch-floor to Statsig/PostHog; standalone WTP for joined report vs. free renewal incentive; % of 6,000-9,000 base already dual-product; SOC2/access-control cost/timeline; usage-based vs flat WTP performance.
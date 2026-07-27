**DIGEST — Unit Economics Module**

**Value Creation**
- Core value: collapse manual LaunchDarkly log + Pendo analytics join (spreadsheet/warehouse) → automated flag-outcome correlation.
- FPR claim: ship-to-decision time weeks→days — **unvalidated**, per Discovery Plan (attitudinal until paired account moves budget).
- Secondary value: audit trail for CTO release-risk convo — **speculative**; JTBD found CTO doesn't frame problem this way; gated on Platform Engineering Lead integration test passing.

**Cost to Serve** (indicative, unconfirmed)
- LD edge network (multi-region PoPs) = largest fixed cost, persists post-acquisition.
- New bi-directional flag↔Pendo pipeline = net-new eng + compute (not yet built, per Gap Analysis).
- FPR commits dedicated integration specialist, first 90 days/customer.
- Both keep separate SOC2 Type II short-term = additive, not consolidated, audit cost.
- Two-buyer motion (CTO+CPO) → likely two account teams/deal → higher CAC than single-threaded sale.
- No verified LD gross margin/hosting baseline.

**Pricing Mechanic**
- Recommend "linked release" metering: per-month fee scaled to # flags joined to Pendo outcome ("measured rollout"), not per-seat/MAU.
- Only defensible if integration is real (Moat Deep Dive: switching-cost score 2, declining); DIY warehouse join = $0 cost to customer.

**Pricing Comparison**
- LD enterprise deals: $40K–$80K (ICP module), usage-based.
- Statsig/PostHog undercut via unified events pricing/free tier. Premium positioning only defensible via unproven native join.

**Scenarios** (ARR, linked-release add-on only)
- Conservative ($8K–12K/yr): 10cust=$80K–120K; 25=$200K–300K; 50=$400K–600K
- Base ($15K–25K/yr): 10=$150K–250K; 25=$375K–625K; 50=$750K–1.25M
- Optimistic ($30K–50K/yr): 10=$300K–500K; 25=$750K–1.25M; 50=$1.5M–2.5M
- Gated on Platform Eng Lead sponsorship clearing.

**Migration Path**
- v1: bill existing Pendo (MAU-tier) + LD (usage-based) contracts unchanged; linked-release sold as add-on SKU, not replacement.
- Full consumption-metric unification deferred until MVP join proven + signed reference customer (Gap Analysis: 2–3 quarters).
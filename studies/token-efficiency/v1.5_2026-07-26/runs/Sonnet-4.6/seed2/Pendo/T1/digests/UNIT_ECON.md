**VALUE NODES (3)**
- Release-to-insight latency: 3 days → 2 hours (CTO); eliminates half-day post-release forensics (PM)
- Incident prevention: 2 SEV-1s eliminated via flag-gated rollout (CTO/DevOps)
- FSI compliance: 2-year audit remediation → one system; SOC 2 Type II + HIPAA requires 12–24 months to replicate — most defensible vs. DIY

**UNIT ECONOMICS**
- ACV $120K; NRR >120%; 5-year LTV est $850–900K/account
- Enterprise CAC $120–180K (12–18 months ACV); LTV/CAC est 5–7x at scale

**COST TO SERVE (% ARR)**
- Cloud infra 18–22% | CS/support 10–12% | Onboarding/PS 5–7% | Integration engineering 3–5% (transitional, declines after Month 18) | Third-party certs 2–3%
- Blended gross margin: 55–65% (LD edge infra drags vs. pure analytics SaaS)

**PRICING DECISIONS**
- Single metric: Platform MAU (≥1 flag eval + ≥1 behavioral event in period)
- Tiers: Release / Experiment (Month 18+) / Optimize
- Annual contracts only below $100K ACV; overage triggers at flag evals >10x contracted MAU
- Target Optimizely pricing parity; Statsig gap (5–8x entry ACV) is sharpest mid-market exposure

**SCENARIO TABLE (incremental ARR)**
- Conservative $60K ACV | Base $120K ACV | Optimistic $250K ACV
- $100M+ target: 833 accounts at base ACV or 400 at optimistic ACV
- Attach hypothesis 30–40% of 11,000+ accounts = 3,300–4,400; math closes at base ACV if attach holds; **fails at conservative ACV even at full attach**

**CRITICAL DECISION**
- Attach rate = single most load-bearing variable in financial thesis
- Migration: grandfather contracts 12–18 months; bundle at 10–15% discount at renewal; **hard ceiling 15%** — deeper signals no premium and sets permanent pricing floor
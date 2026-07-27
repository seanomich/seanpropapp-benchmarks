# DIGEST: Unit Economics

**Value Levers (ceilings, not WTP)**
- Mid-market RevOps: cycle-time compression (redline days→hours). 500–1,500 contracts/yr; 2–4% pipeline slip on $20–60M = est $400K–2.4M timing risk/customer.
- GC/Legal: throughput w/o headcount ("40% more contracts, same team") + tail-risk on high-risk clauses. FTE loaded cost $100–250K; defer 1–2 hires = est $100–500K/yr.
- Capture compressed by elasticity + "bundled into renewal"; stated WTP discount 30–50%.

**Cost to Serve (estimates, validate)**
- AI inference (grounding + clause gen): est $0.50–3.00/contract. Makes SMB (ACV $2–8K) uneconomic; floor under pricing.
- Corpus ingestion/embedding: $2–10K one-time/account. Onboarding/SE: $5–25K/enterprise land, ~0 self-serve mid-market.
- Gross margin est 60–75% at scale (below DocuSign est 80%+; inference is variable). Flags: model deflation could cut cost 50%+ in 18mo; accuracy may need pricier model; audit tooling cost varies.

**DECISIONS**
- Pricing: consumption add-on on existing seats — per-contract/per-cycle credit, committed annual bundles + overage. + platform access fee (audit/IAM); v2 metered API.
- Price FLOOR: ≥4–6x inference cost.
- Position: parity-to-penetration, mid-market add-on est $15–50K ACV, above "free Copilot"; premium only at enterprise Legal post-accuracy-proof. NOT premium CLM.
- Migration: additive layering, never replace seats; credit-grandfathering pilot→committed-bundle at renewal; shift weight to consumption/API over 2–3 cycles.
- Fund in tranches, gated on accuracy proof.

**Competitor anchors**
- Ironclad/Icertis: $50–150K+/yr. Evisort/LinkSquares: $15–40K/yr. Copilot: bundled ~$30–55/user/mo (WTP anchor).

**Y1 incremental ARR (mid-market, enterprise excluded)**
- Conservative $15K ACV: $150K/$375K/$750K (10/25/50 cust)
- Base $30K: $300K/$750K/$1.5M
- Optimistic $60K: $600K/$1.5M/$3.0M
- $80–150M ARR target = 12–24mo installed-base attach across 1.6M orgs at low-single-digit attach, NOT Y1.
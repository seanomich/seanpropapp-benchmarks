**DIGEST — Unit Economics**

**Value Creation (verbatim figures)**
- 15x cycle compression: 3 weeks → 48 hrs time-to-evidence on feature rollout
- Regressions caught at 200 accounts vs. 2,000
- $200K+ feature bets eliminated from stale targeting segments
- 4 hrs/sprint saved at $150–200/hr loaded = est. $10–15K/yr per PM-engineer pair
- Enterprise uncontrolled rollout incidents: likely >$100K/yr per customer

**Cost Structure (indicative; all figures flagged for validation)**
- Combined gross margin: 68–72% (benchmarks: Amplitude ~70%, Datadog ~74%)
- Cloud infra: 15–20% ARR | R&D: 25–30% ARR (yrs 1–2) | S&M: 35–45% ARR | CS: 10–12% ARR
- Critical unknown: LD sub-millisecond flag eval infra cost — request AWS/GCP billing in diligence

**Pricing Unit Decision: Monthly Active Contexts (MACs)**
Distinct users/entities evaluated monthly across Pendo (behavioral) + LD (flag targeting). Extends LD's existing dimension. DIY replication est. $1–3M.

**Tiers:** Growth ≤100K MACs $40–80K/yr | Platform 100K–1M MACs $80–150K/yr | Enterprise 1M+ custom

**Competitive Positioning Decision:** Premium to Statsig ($20–60K) and PostHog ($5–20K); parity-to-modest-premium vs. Amplitude ($60–100K). Bundle must deliver 20–30% savings vs. separate Pendo+LD contracts.

**Scenario ARR (net-new above $200–250M base)**
- Conservative: 10 customers × $70K = $700K
- Base: 25 × $100K = $2.5M
- Optimistic: 50 × $130K = $6.5M (requires CTO mandate; integrated NRR 120%)

**Cross-sell CAC:** $5–15K vs. $40–80K new logo — conservative case economically sound.

**Migration Decision (3 phases)**
- M1–6: Optional MAC bundle + 15% consolidation discount at renewal; no forced migration
- M6–18: Side-by-side comparison at renewals; target 40%+ overlap accounts converted by M18
- M18+: New customers MAC-only; legacy absorbs 10–15% uplift or migrates. Rule: do not lead with migration where switch increases cost.
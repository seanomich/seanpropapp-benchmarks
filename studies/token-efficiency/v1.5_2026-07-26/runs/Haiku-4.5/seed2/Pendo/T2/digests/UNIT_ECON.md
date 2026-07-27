# DIGEST: Unit Economics — Load-Bearing Content

## VALUE & COMPETITIVE MOAT
- **Primary value creation**: decision latency reduction (CPO flag launch-to-adoption visibility: 5–7 days → est 4 hours)
- **Enterprise (500M+ ARR)**: $5–15M annual impact = 2–5 FTE freed ($200–400K) + 15–25% feature velocity lift ($1–5M revenue impact) + 2–5% margin risk reduction
- **Mid-market (50–100M ARR)**: $500K–2M annual; 1–3 FTE freed + 10–20% velocity lift
- **Moat durability**: <1 hour flag-to-insight latency defensible 12–18 months only; if drifts to 4–6 hours, switching cost collapses and pricing power erodes to parity

## COST STRUCTURE
- **Gross margin target**: 65–70% (post-consolidation)
- **Per-customer/month cost**: Pendo $30–100, LaunchDarkly $40–120
- **Support scaling**: enterprise 5–10% revenue, mid-market 15–20%
- **Cost dependency**: % customers processing >1M daily flag evaluations (determines linear vs fixed-cost model) — **unvalidated**

## PRICING MECHANICS (BUNDLED TIERED)
- **Rationale**: price by value proxy (org size + MAU + flag volume), not seat count
- **Tiers**: $800/mo (5K MAU, 50 flags) → $3K/mo (50K MAU, 300 flags) → custom (500K+ MAU)
- **Competitive positioning**: 20–30% discount vs separate purchase; $2–5K mid-market, $15–30K enterprise
- **DIY threat threshold**: $2K/mo bundled vs $50–200K build cost + maintenance (1+ year payback unacceptable for 18-month expectations)

## SCENARIOS & MIGRATION
- **Year 1 ARR** (base case): 10 customers $3.5M → 50 customers $13.2M; payback 14–18 months
- **Migration policy**: bundled pricing = current combined spend, annual commitment, zero migration cost (protects retention)

## CRITICAL OPEN QUESTIONS
1. Current infrastructure cost per customer-month (flag volume)?
2. % Pendo customers using LaunchDarkly or internal flags?
3. Budget ownership: product, engineering, or infrastructure?
4. Prototype latency validation with top-50 customer flag volumes?
5. Customer WTP driver: consolidation or cost reduction (win/loss evidence)?
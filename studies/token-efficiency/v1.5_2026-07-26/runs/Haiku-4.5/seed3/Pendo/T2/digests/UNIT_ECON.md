# DIGEST: Unit Economics

**VALUE CREATION & PAYOFF**
- Feedback loop: weeks → minutes; test velocity: 5x higher (50–250 variants/quarter); iteration: weekly → daily
- Enterprise annual savings: $150K–$300K (20–30% spend reduction); payback: 30–60 days
- Coordination overhead: 1–2 days → real-time
- Tool spend reduction: 10–15% annually

**COST-TO-SERVE (Per Customer)**
- Infrastructure: $8K–$15K/mo (large); $1.5K–$3K (small); flag eval <5ms SLA; analytics 10K–100K events/sec
- Gross margins: 60–70% (large); 60–65% (small)
- Implementation: $10K–$20K; 4–8 weeks; amortized 5–8% Y1 revenue drag
- Compliance/data: $2K–$5K annually
- **Assumption flag:** 15–20% incremental cost to Pendo for flag-event ingestion; actual margin depends on customer volume

**PRICING MODEL**
- Fixed: Developer/QA seats $40–$60/mo; product seats $30–$50/mo
- Variable: Adoption events $0.02–$0.05 per 1K events
- Professional services: $15K–$50K implementation; $10K–$20K annual optimization

**PRICING POSITIONING**
- Incumbent stack (LD + Mixpanel): $1.2K–$28K/mo → bundled $1.5K–$15K/mo (15–25% discount)
- Competitors: Harness ($500–$10K), Unleash ($100–$2K)—none offer adoption analytics depth
- **Strategic judgment:** Bundled pricing differentiates on integration quality, not point-solution price competition

**SCENARIO YEAR 1 ARR** (assumes LD baseline $60M–$80M)
- Conservative: 85% retention, 15 logos → $53.6–$63.6M
- Base: 90% retention, 30 logos → $60.6–$81.6M
- Optimistic: 92%+ retention, 50 logos → $69.2–$92.2M

**MIGRATION STRATEGY** (DECISION)
- Parallel operation: 4–8 weeks; hybrid approach recommended
- Grandfather >$500K annual contracts for 18mo (NRR preservation)
- Deploy 25% bundled discount aggressively mid-market within 6mo (adoption velocity)
- Avoids price-normalization risk while balancing revenue and adoption

**Critical Open Questions**
1. LD current ARR/NRR/churn by segment?
2. % LD customers using Pendo/Mixpanel/Amplitude? (validates 15–20% overlap thesis)
3. Incremental infrastructure cost to bundle at scale?
4. Willingness-to-pay for bundled vs best-of-breed (15–20% discount motivation)?
5. Churn risk if Pendo brand alienates DevOps buyers?
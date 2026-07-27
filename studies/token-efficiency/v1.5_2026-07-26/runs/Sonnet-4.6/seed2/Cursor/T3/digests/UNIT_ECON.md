## DIGEST — Unit Economics

**Benchmarks (verbatim)**
- Mensah: 40-file/3-service task, 1.5 sprints → 2 days
- Chen: 40% more features/quarter, unchanged headcount
- Okafor: onboarding 2 months → 1 week

**Value Math**
- 500-dev org × $200K fully-loaded = $100M labor spend
- 40% productivity gain = $40M/year output value; $80K/dev/year
- Cursor at $40/user/month ≈ 0.6% value capture rate
- **Decision:** value capture intentionally low to accelerate PLG; thesis requires rate to rise as stateful indexing builds switching costs

**Cost Structure**
- Inference: 20–40% of revenue (single largest uncertainty)
- Infrastructure: 5–10% of revenue
- Enterprise CS: $1K–$5K/account/year
- PLG CAC: $50–$200/seat; Enterprise CAC: $5K–$25K/deal
- **Decision:** gross margin 60–80%, not 80%+ SaaS-typical — inference scales with usage, not seats
- **Risk:** OpenAI/Windsurf conflict could deteriorate COGS 10–15 margin points with no short-term mitigation

**Pricing**
- **Decision:** hybrid model is most defensible — $40 Business / $60–$80 Enterprise base + pooled compute credits; overages per session
- Competitors: Copilot Enterprise $39, Amazon Q $19, Tabnine $12–$39, Windsurf $10
- **Decision:** $40 base becomes indefensible without stateful indexing if Copilot bundles into M365 within 12 months

**Enterprise ARR Scenarios (Year 1, additive to $100M+ PLG ARR)**
- Conservative: 10 customers × $50K ACV = $500K
- Base: 25 × $100K = $2.5M; 250-seat blended at $33/seat
- Optimistic: 50 × $250K = $12.5M; 500+ seats at $40+
- $9B valuation requires $400–$500M total ARR

**Migration Sequence (decision)**
1. Q1–Q2: compute credits as visible add-on, base price unchanged
2. Renewal: convert to hybrid, floor matched to current usage
3. Month 12: retire seat-only for new customers, honor existing annuals
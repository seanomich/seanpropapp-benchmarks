# DIGEST: Unified Release & Analytics Platform Acquisition

## FIGURES & OUTCOMES
- **Speed gains**: Release decisions 14→3 days; rollbacks 45min→10min; audits 14→2 days
- **Adoption**: VP Engineering + Product interviews cite context-switching as top-3 pain
- **Lead conversion**: 35% from LaunchDarkly→integrated platform
- **Target ICP spend**: $300K–750K/yr on separate tools
- **Technical baseline**: Flag latency p99 <10ms at billions/day; analytics on separate optimized pipeline
- **Integration window**: 2–3 weeks (parallel legacy systems during transition)

## BUYERS & SEGMENTS
- **Personas**: VP Engineering, VP Product (joint JTBD)
- **ICP**: Enterprise SaaS $100M–$1B+, 50+ engineers
- **Verticals**: FinTech, Healthcare, SaaS (compliance-driven premiums)

## THREE UNVALIDATED ASSUMPTIONS (MUST VALIDATE)
1. VP Product chooses consolidation over depth (Amplitude still observed preferred)
2. Release governance ranks top-3 for VP Engineering buying decision
3. Unified workflows justify 80%+ NRR; 30% faster decisions = stickiness

## CRITICAL TECHNICAL GATES (BY MO 6)
- Analytics query latency parity with flag evaluation
- API completeness for Platform Engineers; missing = custom wrappers → churn
- Flag–analytics data sync <1 min drift or release-impact unreliable
- Build order: APIs (m1–4) → observability layer (m4–8) → audience segmentation (m8–12)

## REVENUE TARGETS & ECONOMICS
- **MVP**: 4–6 months (impact dashboard + basic correlation)
- **Full vision**: 12–18 months
- **Unit economics**: CAC $80K–120K; LTV $2.5M–3.5M; payback 8–12 months
- **Year 1**: $120M combined, $8–12M upsell (10% NRR)
- **Year 2**: $150M+, 15%+ NRR
- **Year 3**: $200M+, 20%+ NRR → $1.6B–2B exit (8–10x multiple)
- **CRITICAL GATE**: If Year 1 NRR <5%, thesis failing; pivot or sell to strategic buyer

## BIGGEST RISK
Integrated platform perceived as compromised (weaker analytics than Amplitude, less reliable flags). Prevention: bulletproof single workflow (VP Eng + VP Product joint release-impact analysis) before expanding.
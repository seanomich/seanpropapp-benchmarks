# MOAT DEEP DIVE – DIGEST

## 7 Powers Scorecard (Helmer)
| Power | Score | Trend | Load-Bearing Facts |
|-------|-------|-------|-------------------|
| Switching Costs | **2** | ↓ | Could reach 3 if integration <1hr latency + deep embedding = 12–18mo lock-in. Evidence: none. Eroding: DIY viable 4–8 weeks/$50K–200K. |
| Process Power | **2** | → | Compliance (SOC2, FedRAMP) = market requirement, not differentiation. CS strength unproven unique. |
| Branding | **2** | → | Split brands (Pendo/LaunchDarkly), no positioning clarity, no trust/pricing premium vs Amplitude/Harness. |
| Scale Economics | **2** | ↓ | GenAI erosion. No unique cost structure. Cross-customer data leverage unproven. |
| Network Effects | **1** | → | Pure B2B SaaS, no multi-sided dynamics. |
| Counter-Positioning | **1** | → | Same move as every competitor; not differentiated. |
| Cornered Resource | **1** | → | No exclusive partnerships, licenses, or proprietary datasets. |

**Competitive window:** 12–24 months before Harness/Amplitude ship integrated offerings.

## Replication Threats

**DIY:** 5–15 engineers, 8–12 weeks, $50K–200K prototype flag+analytics. **Cannot easily build:** 15-year tail (SDK backward compatibility, webhook 99.99%, audit trails, permissions at scale). **Pricing pressure:** 12 months. **Full displacement:** 24–36 months.

**Agentic:** Agents automate flag lifecycles end-to-end in 18–24 months. **Critical pivot:** Pendo becomes API-first intelligence layer (agents query insights) *or* plumbing (agents pull raw state). UI-first products fall to plumbing; execution risk is severe.

## Riskiest Assumptions

1. **Integration latency <1 hour** — Evidence: manual = 5+ days. If actual is 4–6 hours, switching-cost advantage erodes.
2. **Cross-sell 40–50% in 24 months** — Evidence: zero pilots. If 30%+ overlap + 10%+ churn, lands at 15–20%; cuts Year 2 revenue 40–50%.
3. **Message shift to "flag intelligence" within 12–18 months** — Evidence: brand = adoption analytics. If fails, commoditizes 18–24mo at 7–9x vs 12–15x target.

## Core Decision
**Moat is proprietary intelligence (revenue impact prediction, anomaly detection, cohort churn risk), not consolidated UI.** If UI-only, DIY viable 12 months; commoditization 18–36 months. **Execution risk: API-first transition. Most legacy SaaS fail.**
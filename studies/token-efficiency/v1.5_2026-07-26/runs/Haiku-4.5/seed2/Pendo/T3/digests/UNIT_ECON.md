# DIGEST: Unit Economics

## VALUE & COST BASELINE
**Value:** 2-day context-switching overhead → hours; 5-7 day analytics lag → same-day decisions. 40% coordination overhead reduction. Quantified: 5-10 additional shipped features annually per customer = $500K–2M revenue impact (mid-market $50M ARR).

**Cost-to-Serve:** $10–50K annually per customer (infrastructure, support, R&D). FedRAMP adds $500K–2M one-time, $200–500K annually. **Critical assumption unvalidated:** flag evaluation latency additive to pipeline vs. requires architectural changes (doubles cost if latter).

## PRICING MECHANIC (DECISION)
**Adopted:** Hybrid consumption model (seats + feature evals + experiments + WAUs). **$150–500K ARR per customer** (org size + velocity). Examples: 500-person, 50 flags/quarter → $250–400K; 5K-person, 500 flags → $400–700K.

**Alternative (rejected as conservative):** Bundled seat-based + 20–30% discount vs. standalone; preserves predictability, sacrifices high-velocity uplift.

## COMPETITIVE POSITION
Bundled $150–500K ARR = parity to slight premium vs. combined standalone ($100–450K). **Undercuts Amplitude + best-of-breed flags.** Defended by consolidation friction + adoption velocity framing.

## YEAR 1 SCENARIOS (ARR)
| Scenario | ACV | 10 Customers | 25 | 50 |
|----------|-----|--------------|----|----|
| Conservative | $200–350K | $2–3.5M | $5–8.75M | $10–17.5M |
| **Base (DECISION)** | **$350–550K** | **$3.5–5.5M** | **$8.75–13.75M** | **$17.5–27.5M** |
| Optimistic | $550–850K | $5.5–8.5M | $13.75–21.25M | $27.5–42.5M |

Base assumes $100–150M incremental Year 1 revenue (400–600 new + cross-sell customers).

## MIGRATION (DECISIONS)
- **Pendo customers:** bundled upgrade, 20–30% discount, 90-day LD adoption SLA. Target: 25–35% attach in 18mo.
- **LD customers:** Pendo analytics at 40–50% discount if bundled.
- **Dual users:** $250–350K floor.
- **Competitors:** free 30-day pilot.

## UNVALIDATED ASSUMPTIONS (BLOCKING)
1. % Pendo base using external flags (limits cross-sell ceiling)
2. Why LD customers avoid native analytics/Statsig (messaging dependency)
3. Actual support cost-per-customer ($10–50K assumption)
4. Persona price elasticity (VP Product vs. VP Engineering)
5. Latency defection threshold (<150ms assumed)
6. Current dual Pendo + LD penetration (determines renewal vs. acquisition)
7. Statsig/Split.io migration effort (CAC, ramp sensitivity)
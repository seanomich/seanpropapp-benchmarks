# DIGEST: Gap Analysis

## CRITICAL DECISIONS (Non-Negotiable)
- **Scope:** LaunchDarkly API/SDK parity (zero regression) + adoption analytics embedded in flag workflows + programmatic adoption APIs for agents
- **Deadline:** Adoption APIs by **Q3 2026**; execution delay beyond **Q2 2027** forfeits first-mover defensibility vs. Harress/GitHub
- **Churn threshold:** >**15%** DevOps segment churn reverses acquisition economics
- **MSP definition:** NOT full parity—minimum credibility to win early customers + LD base retention; parallel operation **4–8 weeks**

## CRITICAL GAPS (Must Close)
| Gap | Severity | Must-Have | Action |
|---|---|---|---|
| Adoption API (agents need real-time health signals) | Critical | Programmatic flag state + adoption metrics, single call | Ship by Q3 2026 |
| DevOps persona acceptance (LD base is DevOps-first; perceive Pendo as bloat) | Critical | Separate DevOps SKU; messaging = safety, not velocity | Validate with 10 CFOs; develop churn-prevention messaging |
| SDK completeness | Major | 3 languages v1 (JS, Python, Java) → **40–50%** addressable; full coverage → **80–90%** | Add others v1.1 |
| Bundled pricing validation | Major | **$150K–$250K** annual savings narrative (18mo payback) untested | Customer consensus testing; impacts ARPU **15–20%** vs. **25–35%** |
| Migration complexity | Major | Data consistency tooling; **4–8 week** parallel operation | Enterprise implementations **6–8 weeks** vs. **4–6 week** target |

## v1 SCOPE
**In:** LD SDKs/APIs, correlation dashboard, unified segments, adoption health signals, REST APIs  
**Out:** Autonomous agents, advanced cohorts, freemium/self-hosted, relay proxy simplification, full SDK coverage  
**Gray:** DevOps-only SKU, relay modernization, finserv compliance depth

## THREATS
- Poor adoption API → agents adopt Harness/GitHub interfaces; Pendo loses control plane  
- >**15%** DevOps churn → destroys LTV  
- Bundled pricing too high → customers choose separation
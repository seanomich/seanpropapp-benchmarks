## Gap Analysis DIGEST

**Current State vs. Target**
- Optimus: pre-commercial factory robot, COGS $100K+, zero care-setting deployment, no FDA pathway, no insurer engagement, no EHR integration
- Press release target: sub-$30K COGS, METI-authorized Japan pilot, named insurer, FDA de novo in review

**Critical Path Decision**
Japan METI pilot is the minimum condition unlocking every downstream dependency. No substitutes.

**MSP Definition**
Supervised shadow-mode, 2–3 Japanese SNF facilities; 3 ADLs (ambulation support, medication delivery, transfer assistance); nursing oversight; Tesla holds full liability; named insurer formally co-piloting coverage terms.

**V1 In / Out**
- **In:** 90%+ ADL completion under direct supervision; 24/7 hardware SLA; manual incident logging; Tesla indemnification + insurer co-signature; METI sandbox authorization
- **Out:** autonomous unsupervised operation; EHR integration; fleet analytics; RaaS pricing; US revenue; home navigation

**Non-Negotiables (any one failure kills v1)**
METI sandbox auth; Tesla primary liability indemnification; named insurer in pilot; 90%+ task completion; zero reportable incidents over 90-day window

**Gap Severity + Effort**
| Gap | Severity | Effort | Decision |
|---|---|---|---|
| COGS $100K→sub-$30K | Critical | XL / 5+ yr | Cannot defer — scale program starts now in parallel |
| ADL reliability, unstructured env | Critical | XL | Deferrable behind shadow-mode + nursing backstop |
| FDA de novo | Critical | L / 5+ yr | Japan evidence is only credible accelerant |
| Insurer coverage (Lloyd's, Zurich, Chubb) | Critical | M | Insurer veto is absolute per ICP; Japan data is unlock |
| EHR (Epic/PointClickCare) | Major | M | V2 blocker only; manual logging acceptable in v1 |

**Gray Zone (team judgment required)**
- Transfer assistance: highest COO value, highest DON liability — include all 3 ADLs or launch ambulation + medication delivery, add transfer at month 6
- On-device vs. cloud inference: latency/reliability in care settings uncharacterized; affects 24/7 SLA commitments
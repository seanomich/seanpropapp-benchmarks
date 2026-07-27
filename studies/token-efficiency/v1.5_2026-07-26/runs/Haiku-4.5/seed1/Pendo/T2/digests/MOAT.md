**DIGEST: Moat Deep Dive**

**7 Powers Scorecard**
| Power | Score | Trend |
|---|---|---|
| Switching Costs | 3 | ↓ |
| Process Power | 3 | ↑ |
| Branding / Cornered Resource / Counter-Positioning / Scale | 2 | mixed |
| Network Effects | 1 | → |

**Core Finding:** No Power ≥4. Near-term advantage via workflow stickiness; no durable moat.

**Switching Cost Erasure Timeline**  
GenAI compression: rearchitecture 6–12 mo (2025) → 6–12 weeks (2027). LaunchDarkly governance defensible only in FinTech/Healthcare niche ($400M–700M of $4B+ TAM, 2–3 yr horizon). Consolidation is table stakes—Amplitude can add governance; Harness can add analytics.

**DIY Replication Cost (Team + AI)**
| Capability | Build | Parity@12mo | Blocker |
|---|---|---|---|
| Flags | 4–6 mo | 70% | Multi-language SDKs, audit trails, <10ms p99 latency |
| Analytics | 2–3 mo | 80% | Amplitude cohort depth; dual-tooling risk |
| Governance | 6–9 mo | 60% | SOX/HIPAA integration (domain expertise gap) |
| Real-time Sync | 8–12 mo | 40% | Sub-5-minute latency at scale (unfinished pipeline) |

Burndown: 12–15 engineer-months by month 9; maintenance tax 2–3x build cost over 24 mo.

**Critical Assumptions (Risk Rank)**

**#3 — HIGHEST RISK:** Switching cost + Process Power sustain premium 3–5 years.  
Must-have: <5 min sync + proactive agentic innovation. Current: 15–30 min sync; innovation track record mixed. Assumption fails if Pendo ships static (consolidation without forward automation).

**#2 — HIGH RISK:** VP Product consolidates Pendo analytics over Amplitude.  
Must-have: 85%+ Amplitude depth. Current: 70% parity, perceived as compromise tool. Amplitude's 15-year moat widening faster than Pendo closes gap.

**#1 — MEDIUM RISK:** Integrated workflow reduces friction 30%+ via <5 min sync.  
Must-have: Real-time analytics-flag correlation. Current: 15–30 min; real-time pipeline work incomplete. Failure collapses entire value prop.

**Downstream Gate:** Defensibility hinges on proactive investment in agentic release orchestration. Without it, switching cost collapses within 3 years.
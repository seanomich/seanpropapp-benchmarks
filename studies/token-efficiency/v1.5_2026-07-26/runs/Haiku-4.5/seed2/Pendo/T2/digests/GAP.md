**DIGEST: Gap Analysis**

**CRITICAL GAPS**

| Gap | Current State | Severity | Effort | Risk |
|---|---|---|---|---|
| Latency <1 hour (flag-to-adoption) | Manual correlation: 5+ days | Critical | 10–14 weeks | If drifts to 4–6hr, positioning collapses |
| UX Coherence | Two separate tools; misaligned terminology | Critical | 6–8 weeks | If bolted-on, adoption 15–20% (vs 40–50% target) |
| API/Programmatic Maturity | No unified flag-state queries; teams bypass Pendo | Major | 8–10 weeks | Direct API use erodes consolidation value |

**MSP (v1) REQUIREMENTS**
- CPO: flag name → Pendo funnel → adoption by variant in 60 min (single dashboard)
- Mandated: real-time flag ingestion, funnel recalc on flag updates, unified UI, Terraform provider, SOC2 Type II + immutable audit trails

**EXPLICIT v1 EXCLUSIONS**
- Advanced experimentation (power analysis, sequential testing)
- Autonomous flag orchestration
- Sub-100ms optimization, multi-cloud federation, FedRAMP
- Natural-language cohort creation

**GRAY ZONE** (team judgment)
- Statistical significance: basic version (20%+ lift detection), defer Bayesian to v2
- Slack/Teams notifications: cut v1, revisit post-stabilization

**TIMELINE & GO/NO-GO GATES**
- Build: 12–18 weeks (parallel compresses to 12)
- Pilot: 12 weeks (20–30 Pendo enterprise accounts)
- **Gate 1 (Week 16)**: Latency demo <1 hour
- **Gate 2 (Week 28)**: Pilot cross-sell >30%
- **Valuation trigger**: If latency >1hr OR pilot <30%, shift to defensive acquisition → −30–40% exit value

**KEY NUMBERS**
- Latency target: 60 minutes
- Cross-sell adoption target: 35–50%
- Pilot minimum: 30%
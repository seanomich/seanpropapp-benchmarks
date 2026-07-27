# JTBD Digest: Pendo + LaunchDarkly Consolidation

## Personas & Load-Bearing JTBDs

| Persona | Budget/Authority | Primary JTBD | Trigger / Value Proof |
|---------|---------|---------|---------|
| **CPO/VP Product** | $200K–500K, final decision | Unified visibility + adoption metrics; 70% faster decisions | Single-pane-of-glass proving feature impact within 48 hours |
| **VP Eng/CTO** | Daily operator, veto power | Integrated flags + orchestration + incident detection | 40%+ homegrown infrastructure reduction; API-first; no security audit |
| **Director Analytics** | Bridge role; backlog blocker | Self-service dashboards auto-connected to flag state | Instrumentation wait elimination; 5 days → 4 hours latency |
| **Eng Manager/Tech Lead** | Daily implementer; friction point | Flag + rollout + monitoring in one platform | API-first CI/CD auto-deploy; no coordination chaos |
| **Platform/DevOps** | Programmatic orchestration, non-negotiable | Flag state + webhooks + queryable audit trails | Kafka event streaming; native Terraform provider; autonomous agent support |

## Current Workarounds
- Manual tool stacking (Pendo + LaunchDarkly + spreadsheets + Slack)
- Homegrown flag systems + separate incident alerting
- Custom webhooks, fragile wrapper integrations

## Strategic Judgments (Preserved Verbatim)

**Scope**: OPERATIONAL consolidation (not primary). Core JTBDs achievable via either platform alone or competitors (Harness, Amplitude).

**Success lever**: Execution quality exclusively. Tight integration (sub-48h insight latency, zero API friction) → expansion via CPO + Analytics; bolted-together integration → adoption stall + churn acceleration.

**Stickiness linchpin**: DevOps Engineer. Superior API/event-stream/audit coverage → stay; weak coverage → wrapper layers + competitor migration.

**Outcome ceiling**: Exceptional execution → defensible platform. Mediocre execution → consolidation churn play.
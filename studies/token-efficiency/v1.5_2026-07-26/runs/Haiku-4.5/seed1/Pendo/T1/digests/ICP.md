## DIGEST: Ideal Customer Profile

**ICP CORE**
- **Target:** Mid-market to enterprise software (1,000+ engineers, $500M+ ARR, multi-weekly releases)
- **Architecture:** Engineering-driven, cloud-native, established DevOps
- **Budget holders:** VP Engineering ($60K–$150K annual), secondary VP Product & CTO
- **Trigger events:** incident rates, regulatory pressure, flag sprawl bottlenecks

**PERSONA FITS (1–5 scale)**
| Persona | Fit | Load-bearing fact |
|---|---|---|
| VP Engineering [Enterprise] | **5** | Core LaunchDarkly value (safe deployment, flag management) |
| CTO [Regulated: FI/HC] | **5** | Control + audit trail + behavioral evidence (auditor compliance) |
| VP Product [Enterprise] | **4** | Risk-based rollout decisions via Pendo |
| Engineering Manager [SaaS 100–1k] | **4** | Velocity fit; price-sensitive, may resist bundling |
| DevOps/Release Manager | **3** | Power user; not budget-driving |
| Platform/Infrastructure Engineer | **2→4** | Agentic DevOps orchestration (12-month horizon) |

**THREE CRITICAL GAPS — DECISIONS REQUIRED**

1. **Compliance/Security Officer [FI/HC]:** May gate tooling; budget assumption (CTO) may not hold.  
   → *DECISION: Confirm decision-flow before pricing.*

2. **Data Privacy Officer [GDPR/CCPA]:** Pendo's data collection + LaunchDarkly flags controlling data export = privacy surface risk.  
   → *DECISION: Test friction with existing Pendo customers in regulated sectors before cross-sell.*

3. **Ops-culture mismatch:** LaunchDarkly (feature-flag focus) may not resonate with ops-first teams (prefer PagerDuty, Splunk).  
   → *DECISION: Validate resonance as Pendo expands into infrastructure/managed-service verticals.*
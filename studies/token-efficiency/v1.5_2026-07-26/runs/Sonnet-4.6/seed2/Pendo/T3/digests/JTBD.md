**JTBD MODULE DIGEST**

**Persona Selection** (rules: 2 Buying Office min, 2 User min, 1 any)
- Buying Office: VP Eng/CTO; CPO/VP Product
- Key Users: Product Manager/Growth PM; Platform/DevOps Engineer
- Agentic/Integration: Developer/Integration Engineer

**Per-Persona Load-Bearing Content**

- **VP Eng/CTO** — JTBD: one control plane (flags + outcome measurement). Workaround: LD + Datadog + Pendo/Amplitude, no unified view. Trigger: post-rollout incident analytics can't explain; board R&D ROI demand.
- **CPO/VP Product** — JTBD: behavioral adoption data tied to rollout cohort; ramp/rollback in hours, not weeks. Workaround: manual SQL join of LD flag data + Pendo event data; multi-day async cycle. Trigger: competitor ships + measures in same sprint; exec asks why insight takes 3x longer.
- **PM/Growth PM** — JTBD: target by behavioral cohort. Workaround: Pendo→LD sync via CSV or custom API script; targeting logic duplicated in two tools. Trigger: failed rollout from misaligned segment targeting.
- **Platform/DevOps** — JTBD: automated lifecycle management + stale-flag detection. Workaround: manual spreadsheet audits, periodic cleanup sprints. Trigger: production incident from orphaned flag.
- **Developer/Integration Eng** — JTBD: single API (flag state + usage analytics). Workaround: custom scripts stitching LD REST API + Pendo REST API; break on SDK version updates. Trigger: native unified REST/GraphQL API or first-party CI/CD plugin.

**Explicit Decisions / Strategic Judgments**
- Core unmet job: connecting flag targeting context to behavioral measurement in one workflow — a real, underserved need.
- **DECISION:** GTM bundle without integrated segment/event context leaves CPO and PM primary jobs completely unmet; only solves IT Procurement's consolidation job.
- **DECISION:** Must build a genuine shared data layer — unified REST or GraphQL returning flag state + correlated usage events in a single call.
- **Critical assumption:** Deep product integration achievable within 12–24 months. If integration stays UI-level only, Amplitude+Split.io and Optimizely retain credible counter-narrative.
- **DECISION:** Combined $5B+ enterprise value premium is very difficult to justify without deep integration.
- **12-month horizon flag:** AI teams embedding flags into LLM prompt-variant pipelines shifts unified API surface from developer convenience to retention-critical requirement.
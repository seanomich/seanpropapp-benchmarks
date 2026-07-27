**JTBD MODULE DIGEST**

**Personas (B2B rule: 2 Buying Office / 2 User / 1 Remaining)**
- VP Engineering — Buying Office; LaunchDarkly primary buyer; $100–300K/yr budget; job: progressive rollout + instant kill switch; switching trigger: production incident from flag misconfiguration
- VP Product/CPO — Buying Office; Pendo primary buyer; cross-sell conversion target; job: behavioral evidence tied to feature cohorts; switching trigger: board-level roadmap miss with no data trail
- Staff/Principal Engineer — Key User; primary LaunchDarkly retention driver; churn signal = SDK perf regression or availability event; workaround is already the vendor
- Product Manager — Key User; bridge persona between Pendo analytics and LD flags; job: interpretable experiment results for ship/kill; today manually reconciles LD Experimentation + Pendo in spreadsheets — unified value entirely theoretical
- Agentic Tool Builder/AI Engineer — Remaining; fastest-growing demand vector; job: programmatic flag eval inside inference pipelines + output telemetry; switching trigger: model failure with no rollback or governance review flagging absent controlled-deployment infra

**Strategic Judgments (must hold across modules)**
- Agentic is the one persona where flag control + behavioral telemetry = genuinely one job; strongest convergence argument for the deal
- Unified Pendo-LD API linking telemetry to flag state per inference event does not exist → agentic use case is LD-only sale with zero Pendo differentiation until built
- Core investor risk: VP Eng and VP Product solve different jobs, different switching triggers, separate procurement cycles; platform bundle assumption is unvalidated
- Honest read: deal creates cross-sell surface + product narrative; does not yet solve a unified job either customer base actively pulls on
# DIGEST: Unit Economics

**Value Creation**
- Core value driver: governed shipped-work per engineer (accurate multi-file authoring + agent task completion → higher PR throughput, lower cycle time, auditable cost).
- Engineer fully-loaded cost: est $150K–250K/yr. Productivity lift 5–10% = est $7.5K–25K/engineer/yr. Seat list: est $240–480/yr. Value-to-price ratio ~20–50x individual.
- Captureable wedge = created value minus model-inference cost. ROI is hypothesis, NOT proven; only NRR by segment validates.

**Cost to Serve** (indicative, needs validation)
- Model inference (variable, dominant, structural margin risk): 30–55% of revenue. Heavy agent users can be gross-margin-negative on flat plans → usage caps matter.
- Cloud/infra: 5–10%. Support/success/SE: 5–15% (rises with enterprise). Onboarding/self-serve: low single digits.
- Blended gross margin: est 45–60% (below SaaS 75–85%) — costliest input bought from competitors.

**Pricing Mechanic — DECISION**
- Hybrid two-part tariff: (1) per-seat subscription (authoring/autocomplete) + (2) metered agent-task compute, org-pooled, admin caps+alerts. 1 credit = 1 agent-task run.
- Price the governed control plane, not the editor (SSO/SCIM, no-train, audit logs, multi-model routing).

**Pricing Comparison** (public)
- Copilot: per-seat bundled, est $10–39/seat/mo. Cursor today: seat+usage, est $20–40/seat/mo. First-party CLIs: pure token metered. Sourcegraph: seat+usage custom.
- Position: parity-to-premium on seat, premium on governance. Don't chase Copilot floor; compete on quality + neutrality-as-sovereignty. Usage component must price near inference cost to deny agentic persona reason to route to cheaper CLI.

**Scenario — Y1 incremental enterprise ARR**
- Conservative ACV $60K: $0.6M/$1.5M/$3M (10/25/50 logos).
- Base ACV $150K: $1.5M/$3.75M/$7.5M.
- Optimistic ACV $400K: $4M/$10M/$20M.
- Spread driven by agent-task attach rate + seat/logo, not logo count. Optimistic depends on agent-task spend through Cursor runtime vs first-party CLIs (gravest unsecured risk per Moat Deep Dive).

**Migration (seat→hybrid, no cliff)**
- Grandfather seats; add agent-task meter additive w/ generous allowance. Org pooled credits + caps/dashboards. Reprice at renewal, bundle governance as enterprise upsell. Expansion from agent-task growth, not seat hikes. Hard caps prevent bill-shock churn to Copilot.

**Open Questions (gating)**
- Negotiated per-token rate/volume discounts (largest margin swing); actual blended GM by cohort; enterprise vs prosumer split + NRR (gates est $29B thesis); agent-heavy user share + per-task cost distribution; enterprise CAC/cycle, LTV/CAC >3x; WTP premium for neutrality/no-train; churn elasticity vs usage bills.
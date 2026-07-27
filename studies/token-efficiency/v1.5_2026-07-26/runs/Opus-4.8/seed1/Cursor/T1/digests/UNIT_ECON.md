**DIGEST — Unit Economics**

**Value Creation**
- Dominant driver: throughput/engineer, not autocomplete.
- Unvalidated claim (Marco Brandt): merged PRs/eng +40%; time-to-first-commit weeks→same-day.
- Loaded engineer cost: est $150K–250K fully burdened (NA).
- Discounted 15–25% output lift = est $25K–50K/eng/yr vs $600–1,200 seat → 20–40x value-to-price at user level.
- Second pool: governance (Priya Nandakumar archetype) — unblocking CISO converts zero-revenue acct to enterprise contract; value = risk removed; justifies premium enterprise pricing.

**Cost to Serve** (indicative; Cursor private, no COGS disclosed)
- Inference pass-through (Anthropic/OpenAI/Google): largest variable line, est 30–60% of revenue for power users; biggest GM swing.
- Cloud infra (retrieval/index/embed/host): moderate, scales with codebase.
- Self-host/VPC (Row B): margin-dilutive, XL effort; forgoes pooled economies.
- Support/onboarding/SOC2: low per-prosumer, rising for enterprise.
- DECISION: post-inference gross margin = single most important unverified diligence number. Central margin risk = fat tail of heavy agent-mode users under flat pricing.

**Pricing Mechanic — DECISION**
- Recommend hybrid: base seat fee + metered "agent compute"/credits with governed spend caps. Spend-cap console = precondition, not add-on.
- Enterprise tier gates: governance, SSO/RBAC, self-host, audit, no-training guarantee.

**Pricing Comparison / Positioning**
- Benchmarks: Copilot $10–39/mo (bundled, distribution-advantaged); Cursor est $20–40 seat+usage; provider CLIs (Claude Code, Codex) raw token.
- DECISION: parity-to-slight-premium on base seat vs Copilot; explicit premium at enterprise/governance tier. Don't compete on price vs Microsoft bundle; compete on governance/model-agnosticism/headless. Penetration at seat layer; premium at governance layer (where NRR decided).

**Scenario — Year-1 enterprise ARR (indicative, ICP 20–2,000 eng; layered on existing prosumer base, NOT total ARR)**
- Conservative ACV est $60K: $0.6M/$1.5M/$3.0M (10/25/50 custs)
- Base est $180K: $1.8M/$4.5M/$9.0M
- Optimistic est $400K: $4.0M/$10.0M/$20.0M

**Migration — DECISION**
- Additive not substitutive. Grandfather seats at renewal (not mid-term). Bundle metered compute as included allowance first (no day-one increase), expose overage once telemetry live. Governance tier = upsell not repackage. Cohort-by-cohort at renewal. Validate assumption-5: <30% downgrade/churn at 20%+ effective increase; if exceeded, slow rollout.

**Open Diligence Numbers**
- Blended inference cost/active seat + agent-mode tail (top-decile vs median).
- Negotiated provider rates/volume commits.
- Enterprise vs prosumer split, ACV distribution, NRR.
- POC governance premium vs free CLIs/bundled Copilot.
- Self-host price floor; margin-positive contract-size threshold.
- Churn elasticity at 20%+ (behavioral).
- Cap/alerting features gating FinOps approval.
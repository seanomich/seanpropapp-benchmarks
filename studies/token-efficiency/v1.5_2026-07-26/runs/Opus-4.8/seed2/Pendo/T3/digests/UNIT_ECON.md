## DIGEST: Unit Economics

**Core value / moat**
- Most valuable activity: closing release-to-outcome loop — wire LaunchDarkly flag → Pendo adoption/revenue on one governed API.
- Defensible layer = **attribution data joining the layers**, NOT any single layer (flags/dashboards/experimentation all price-compressing).
- Quantified outcomes: (1) release-to-insight cycle weeks→hours; (2) failed/unmeasured launches cut "roughly half"; (3) consolidate LaunchDarkly+Amplitude+Statsig → one audited API. One prevented bad launch / halved rollback window = six figures.

**Cost to serve (indicative, unverified)**
- Gross margin 75–82%. Top variable lines: flag-evaluation egress (largest); Pendo event ingest/storage (scales w/ MTUs). Plus high-touch support/CS, onboarding, merged-API build (Large effort, one-time + ongoing run-cost not in either P&L).
- No verified COGS for either private co. Egress + analytics storage move estimate most.

**Pricing mechanic (DECISION)**
- Platform fee + single value-aligned usage meter, NOT seats.
- Meter anchor: **flags-under-management + tracked-outcome volume** (MTUs or measured releases).
- **Governance tier** (SSO, RBAC, audit, data residency) = enterprise floor; most defensible per Moat module.
- Position: **premium-on-the-loop, parity-on-the-parts** — don't beat Statsig on experimentation price (compresses to zero) or undercut OSS on flags; premium only for unified governed API + cross-estate attribution.

**Competitor pricing structure**
- LaunchDarkly: seats + MAU/context flag-eval. Pendo: tiered MAU bands. Amplitude: tracked-user event usage. Statsig: events, aggressive free/low entry, OpenAI-backed price→zero pressure.

**Scenario — Yr1 incremental ARR (indicative, not total account value)**
| Scenario | ACV | 10 | 25 | 50 |
|---|---|---|---|---|
| Conservative (cross-sell only) | $80K | $0.8M | $2.0M | $4.0M |
| Base (parity-plus) | $150K | $1.5M | $3.75M | $7.5M |
| Optimistic (premium holds) | $300K | $3.0M | $7.5M | $15.0M |
- **Load-bearing sensitivity:** optimistic only holds if converged-buyer + unified API both land; else reverts to conservative.

**Migration (DECISION)**
- (1) Grandfather standalone contracts at renewal (no re-papering); (2) platform meter as **additive SKU** (first dollar incremental, not cannibalized); (3) "consolidation credit" funded by eliminated 3rd-party spend.
- Floor: no-less-than-current on conversion; step up only at renewal where value is demonstrated. Sequences price increases behind proven outcome.

**Open validation needs**
- COGS split; real flag-eval egress + Pendo storage per account; % account overlap + standalone ACV (cross-sell base); WTP premium net of 30–50% discount; Statsig/OSS price floor; CAC/payback combined vs standalone.
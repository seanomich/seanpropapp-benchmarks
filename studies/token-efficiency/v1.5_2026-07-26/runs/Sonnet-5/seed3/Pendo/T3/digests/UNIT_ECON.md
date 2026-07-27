**DIGEST — Unit Economics**

**Value Creation**
- Collapses 1-2 wk manual reconciliation (LaunchDarkly + Pendo + spreadsheets) → same-day rollout-to-outcome visibility.
- 10-20 releases/mo mid-market org: eliminates 4-8 analyst-hrs/release @ $75-100/hr = **$3,000-16,000/mo** reclaimed labor. Cost-avoidance estimate only, NOT validated willingness-to-pay.
- Causal (flag state→business outcome) version unbuilt (Gap Analysis); realistic v1 value = **co-located visibility**, smaller than "why release worked" claim.

**Cost to Serve** (indicative, no vendor data — both private)
- ETL joining LD flag-eval + Pendo usage schemas: largest driver, **$2-5M/yr** eng headcount, 12-24mo build window.
- Cloud/storage: scales with MAU (existing cost base).
- Support/onboarding: absorbed into existing CSM structure.
- EMEA compliance (SOC2/GDPR): unresolved, flagged risk.
- Deferring causal engine from MSP v1 sharply cuts near-term cost.

**Pricing Mechanic — DECISION**
- Hybrid: retain MAU-tier base + new **"Release Events"** metric (flag-controlled releases w/ joined outcome tracking), priced per release-cohort above included baseline.
- v1: price co-located dashboard as bundled MAU-tier add-on only. Release Events pricing launches only after causal join ships, targeted **within 12 months of close**.

**Pricing Comparison**
- Harness (Split.io): ~$40-90K/yr bundle. Optimizely/Statsig: ~$20-50K/yr standalone. Amplitude/Contentsquare: ~$30-80K/yr. Combined Pendo+LD today: ~$80-150K/yr (2 contracts).
- DECISION: v1 bundled tier = parity-to-modest-premium vs. two standalone contracts; premium vs. Harness only once co-located visibility live. Pricing ahead of causal-join shipping = credibility risk.

**Scenario Analysis (Yr1 ARR)**
| Scenario | Deal | 10 cust | 25 cust | 50 cust |
|---|---|---|---|---|
| Conservative | $45K | $450K | $1.1M | $2.3M |
| Base | $65K | $650K | $1.6M | $3.3M |
| Optimistic | $95K | $950K | $2.4M | $4.8M |

Slice of prior $150-250M/24mo SOM.

**Migration DECISION**
- Existing dual-customers: automatic bundled-tier discount at renewal, no forced mid-contract change. Net-new: straight to combined tier. Release Events = opt-in add-on, not mandatory.

**Open Questions**: infra spend/MAU; schema divergence; % dual-customer verified; real pricing for co-located vs causal; Harness street price; downsell risk; EMEA cert timeline/cost.
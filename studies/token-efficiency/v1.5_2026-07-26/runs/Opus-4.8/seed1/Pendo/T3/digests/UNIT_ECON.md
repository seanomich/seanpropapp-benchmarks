**DIGEST — Unit Economics**

**Core value / risk**
- Deepest value: trusted same-day verdict tying flag exposure → measured retention outcome; collapses est 2-week, 3-4-tool reconciliation to same-day.
- Value drivers (indicative, unvalidated): (1) reconciliation 2wk→same-day, frees ~¼ analytics/eng experiment-support time; (2) capital reallocation (Feld: 2 bets killed, ¼ eng time saved); (3) support volume down est ⅓ (Berg).
- DECISION/RISK: closed loop serves CPO + Director Analytics strongly, VP Eng only incrementally. Value concentrates where budget does not — core economic risk carried from JTBD.

**Cost to serve (indicative, needs validation)**
- Target gross margin 70-80% (B2B SaaS norm).
- Cost elements: cloud infra for flag eval (largest variable, true marginal cost/eval) + analytics ingestion/storage/query; unified exposure-to-outcome pipeline + reconciled stats engine (Gap Analysis: L effort); CS/solutions eng (heavier — multi-threaded selling); onboarding (FPR: first loop 2-4wks); third-party (egress, CDN, residency sub-processors).
- Pricing-floor drivers: flag-eval volume + analytics event cardinality.

**Pricing mechanic (RECOMMENDED)**
- Three-part, bills outcome not seats: (1) platform fee per connected product/app; (2) usage on analytics MAU + flag evaluations, transparent tiers; (3) seats only for governance/admin.
- AVOID per-employee/pure per-seat (FPR disavowed; invites OSS-flag substitution).

**Pricing comparison + positioning**
- LaunchDarkly: per-seat + MAU usage, enterprise est $50K-$200K+. Statsig: usage-based, generous free tier (penetration). Amplitude: seats + event volume. OSS (Unleash, Flagsmith): near-zero license, self-managed.
- DECISION: premium-to-parity, NOT penetration. Price est 15-25% above stitched Statsig/OSS-flags+cheap-analytics stack. Penetration forfeits thesis. Premium holds only with cross-functional sponsor; absent it, re-rates to commodity "flags+dashboards."

**Scenario Year-1 ARR (illustrative; cross-sell into base; SOM est $80-130M net-new)**
- Combined ACV anchored on $80K mid-market base.
- Conservative (parity): ACV est $60K → $0.6M/$1.5M/$3.0M (10/25/50 cust).
- Base (competitive): est $110K → $1.1M/$2.75M/$5.5M.
- Optimistic (premium): est $180K → $1.8M/$4.5M/$9.0M.
- Spread driven by whether premium holds (gated on WTP + account-overlap kill-conditions), not customer count.

**Migration path (RECOMMENDED)**
- Both carry seat-based today; hard cut risks revenue cliff/churn.
- (1) grandfather existing contracts; (2) new model at renewal, opt-in, value-guarantee floor (bill ≥ current seat spend yr1); (3) bundle closed-loop only on new model (feature pull); (4) co-term both products onto one contract.
- Protect est $330M+ installed base; shift net-new/expansion to metering. Model cannibalization where experimentation overlaps.

**Open questions (validation)**: marginal infra cost/M flag-evals & per MAU; Pendo & LD current gross margins (post-2023); verified account overlap + co-purchase intent; signed premium over Statsig/OSS+analytics at procurement; current blended ACV + NRR in overlap base; multi-threaded selling CAC/CS lift; experimentation duplication → reduced billable usage or reconciliation cost.
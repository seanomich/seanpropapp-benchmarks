**DIGEST — Unit Economics**

**Value Creation**
- Core value: compress time-from-release-to-validated-outcome (feature ROI in days vs quarterly post-hoc reconciliation).
- Manual reconciliation cost (CPO, ~30-person product org): est 0.5–1 FTE analyst, est $75–150K/yr loaded.
- Biggest value = risk reduction: one prevented un-gated-release incident (fintech/healthcare) avoids 6–7-figure cost.
- Secondary: eliminate 1–2 redundant tools from est $100K–$500K/yr stack.
- Value concentrated on product budget Pendo owns; eng-side value (safe progressive delivery) NOT net-new (standalone LaunchDarkly already delivers).

**Cost to Serve** (indicative, unverified)
- Drivers: (1) LaunchDarkly real-time edge flag-eval fleet (heavier than typical SaaS); (2) Pendo event ingestion/storage at MAU scale; (3) high-touch enterprise CS; (4) onboarding net-new est 4–8 wks; (5) third-party (egress, CDN, foundation-model API).
- **Assumption:** blended gross margin est 75–80% (below analytics-SaaS 80–85%). Verify vs internal financials.

**Pricing Mechanic — DECISION**
- Two-part: (1) platform subscription tiered by monitored active users + team seats; (2) usage-based feature-mgmt on flag-eval/context volume.
- Unifying value metric: "monitored users in the closed loop."
- Positioning: **premium-to-parity on the loop, never premium on the flag.** Hold flag-eval at parity (blunt Statsig); modest premium vs stitched best-of-breed stack.

**Scenario — Year-1 incremental cross-sell ARR** (indicative ACV)
- Conservative est $60K ACV: $0.6M / $1.5M / $3.0M (10/25/50 cust).
- Base est $150K: $1.5M / $3.75M / $7.5M.
- Optimistic est $300K: $3.0M / $7.5M / $15M.
- Consistent w/ est $50–100M cross-sell thesis; 9,000-logo base.

**Migration — DECISION (no hard cutover)**
- (1) Grandfather contracts through renewal; (2) bundled price neutral-to-favorable at renewal; (3) monitored-user metric = expansion lever; (4) protect LaunchDarkly usage pricing/SDK roadmap (anti-Statsig/Unleash defection). Expansion opt-in via success, no forced increase.

**Open inputs to verify:** LD gross margin & cost split; usage vs committed revenue mix; true logo overlap & blended ACV; per-product NRR & flag-renewal churn; behavioral WTP signal for loop; eval-cost pricing floor; procurement acceptance of bundled contract.
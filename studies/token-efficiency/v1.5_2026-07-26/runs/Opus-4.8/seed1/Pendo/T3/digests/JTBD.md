**DIGEST — Jobs To Be Done module**

**Personas selected (5): 2 Buying Office, 3 User**
- CPO/VP Product (Buying Office): owns combined-loop thesis; "ship blind" pain; natural champion.
- VP Eng/CTO (Buying Office): largest budget pool (funds LaunchDarkly); anchors deal economics via release-safety job.
- Director Product Analytics/Growth (User): strongest beneficiary of unified flags+analytics+experimentation.
- Platform/DevEx Engineer (User): programmatic/agentic persona; governs flag lifecycle at scale.
- VP CS/Digital Adoption Lead (User): owns post-launch adoption/churn; Pendo's established value.

**Primary JTBD + switching trigger**
- CPO: ship→know adoption/retention→defend roadmap, prove ROI. Trigger: visible flop, or board/CFO ROI demand at renewal.
- VP Eng: risky rollout→progressive-delivery blast-radius control→ship w/o incidents. Trigger: botched release. Pendo adds little here.
- Director: experiment→flags+exposure+outcomes in one place→prove lift w/o reconciling. Trigger: unified exposure-to-outcome pipeline.
- DevEx: flags into CI/CD→governed SDKs+audit+lifecycle APIs→scale w/o debt. Workaround: LaunchDarkly SDKs/IaC, OSS Unleash/Flagsmith. Trigger: governance gaps, agentic/AI-config toggling.
- VP CS: post-launch struggle→in-app guidance tied to exposure→cut churn/tickets. Trigger: rollout-to-adoption signal.

**DECISIONS / strategic judgments (binding)**
- Genuinely unmet, differentiated job = CPO + Director's closed exposure-to-outcome loop (flag exposure↔adoption↔retention, no manual reconciliation).
- Deal solves right problem for only 2 of 5; only secondary for highest-budget persona (VP Eng).
- RISK: economics lean on VP Eng/CTO budget, but release safety already fully served by LaunchDarkly standalone; no JTBD pulls engineering to fund bundle.
- Competitive threat: Statsig + Amplitude attack experimentation job from analytics side at lower price atop "good-enough" OSS flags.
- Agentic note: combined product must be first-class via API (low-latency eval, exported exposure events, webhooks) or engineers bypass UI→OSS flags + warehouse; 12–24mo horizon, un-automatable analytics layer = shelfware.
- Net: right loop for product/growth buyers, attached to engineering budget that doesn't need it → attach-rate and WTP risk concentrate there.
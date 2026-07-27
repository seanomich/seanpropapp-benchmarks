## GAP ANALYSIS — DIGEST

**Structural Verdict**
Gap is architectural, not feature-level: Pendo and LaunchDarkly have separate data models, separate GTM, separate buyer personas. Building post-close.

**Critical Path (sequential; miss any = roll-up priced as platform → 5-7x not 8-12x)**
1. Close at price preserving exit math
2. Shared identity layer built within 4-6 months
3. One named joint customer before Statsig captures mid-market

**MSP Definition**
- Bundled contract at 15-20% below separate renewals
- Flag state as filterable Pendo segment within 5 minutes of flag change (near-real-time, not fully real-time)
- Target: 10-15 overlap accounts (both products already deployed)

**Non-Negotiable v1**
- Bundled contract + 15-20% discount
- SSO / shared login
- Flag state Pendo filter <5 min (unlocks thesis demo)
- Combined audit log export (unlocks HealthTech, FinServ)

**Cut from v1**
- Real-time cohort generation (<30s latency)
- Unified experimentation governance
- MCP/agent APIs
- Engineering-led new logo motion

**Explicit Decisions**
- Shared identity cannot be cut from v2; it is the thesis
- Engineering sales motion required for Year 2 $25-50M ARR cross-sell target; absent from v1
- Gray zone: hire 2 engineering-focused SEs at close (not post-close); validate before full build
- "Launch from Pendo" deep link into LaunchDarkly flag UI = credible v1 nav compromise over full unified UI

**Gap Severity Summary**
| Gap | Timeline |
|---|---|
| Shared identity + event schema | 12-18 months |
| Engineering GTM motion | 12 months |
| Bundled pricing/contract | 2-3 months |
| Unified experimentation governance | 6-12 months |
# DIGEST — Gap Analysis

**Vision vs Reality.** Target (June 2028): one governed system, single flag exposure → trusted experiment verdict + measured retention, no manual reconciliation. Now: two products — Pendo (analytics/guides/DAP) + LaunchDarkly (flags/progressive delivery); no shared identity, no reconciled experimentation engine, no cross-customer benchmark dataset. Gap = integration/data-model, not net-new invention. Critical path: unified exposure-to-outcome pipeline + single trusted stats engine; gate every differentiated claim. Without pipeline = bundle, not platform; competes on price vs OSS flags + cheap analytics.

**MSP.** Productized integration tying LD flag exposure → Pendo adoption/retention for ONE product area, same-day verdict from one reconciled stats engine. IN: shared user/account identity across both SDKs; exposure events into Pendo; one experimentation verdict; single dashboard exposed→adopted→retained for one feature; existing governance (SOC2 Type II, SSO, RBAC, audit) across both. OUT: cross-customer benchmarks; agent-ready APIs as headline; enterprise-wide rollout; HIPAA/FedRAMP; "system of record for outcomes."

**Critical Gaps (effort/risk).**
- Unified exposure-to-outcome data model (identity stitching): **L** — cannot skip; no credible v1 without it.
- Single reconciled experimentation engine: **L** — v1 launchable without (flags+dashboards only) but forfeits premium.
- Cross-product governance (audit/RBAC/residency): **M** — skippable for mid-market v1; mandatory pre-enterprise.
- Cross-customer benchmark dataset: **XL** — cut from v1; v3 moat.
- Agent-ready APIs: **M** — partly cuttable; v1 leans on existing LD surface.

**v1 Non-Negotiable:** shared identity; exposure in Pendo; one reconciled verdict; single closed-loop view (one area); combined governance baseline (SOC2/SSO/RBAC/audit).
**v1 Cut:** cross-customer benchmarks; "system of record" positioning; HIPAA/FedRAMP; multi-area rollout; residency beyond EMEA; agentic tool-builder headline.
**Gray zone:** agent-API depth; experimentation engine v1 vs v1.5; gate v1 to mid-market only. Hinge on unverified account-overlap + WTP findings.

**Gap Table (claim → severity/action):** exposure→retention no reconciliation → Critical/Build · trusted same-day verdict → Critical/Build · unified governance → Major/Build · cross-customer benchmarks → Major/Build(long-horizon) · agent-ready API-first → Minor/Build-Partner · first loop 2–4 weeks → Major/Build.
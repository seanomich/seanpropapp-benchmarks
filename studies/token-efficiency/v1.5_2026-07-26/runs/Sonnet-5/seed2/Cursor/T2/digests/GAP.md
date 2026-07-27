**GAP ANALYSIS DIGEST**

**Core Finding:** Future Press Release = governed/auditable/API-accessible AI coding platform (2yr horizon). Current: Cursor = best-in-class interactive editor, thin compliance, no first-class API/CLI. Gap concentrated in 2 areas (also flagged in JTBD/Competitive Landscape modules): enterprise governance (SSO, audit, residency, certification) and headless programmatic access.

**IDEO Lens:** Desirability = validated (VP Eng/Security personas confirm need). Feasibility/viability = open — must out-build Copilot Enterprise's compliance posture + own model suppliers' (Anthropic/OpenAI) free CLI tools within 12-24 month window. Critical path: certification first, API second.

**MSP (Minimum Sellable Product) — DECISION:** Current Tab/Agent UX + SSO/SAML + basic per-change activity log (who/file/action/when) + regional data residency (min US/EU) + policy-based admin controls. Explicitly narrower than press release's "full auditability"/API claims.

**Effort/Risk by gap:**
- Audit trail/replay: basic=S/M, full replay=L. Basic substitutes for MSP.
- SOC2-equivalent certification: L, 6-12mo timeline outside team control; unlocks ~$0.5-1B regulated pool.
- Data residency: M; unlocks EU/sovereign deals.
- Headless API/CLI w/ SLAs: L/XL; risk = racing Anthropic/OpenAI.
- SSO/SAML+admin console: S, near table-stakes, **only true non-negotiable**.

**v1 DECISIONS:**
- Non-negotiable: SSO/SAML, basic activity log, ≥1 non-US residency option, admin controls.
- Cut from v1: full SOC2/FedRAMP, on-prem/air-gapped, full-SLA API, fine-grained RBAC, IDP orchestration.
- Gray zone (unresolved): audit-log-vs-full-replay scope; API ships read-only-first?; flat vs usage-based enterprise pricing.

**Gap Table severities:** Audit trail=Critical/Build; Compliance certification=Critical/Build+Partner; Headless API=Critical/Build; 4-8wk rollout=Major/Build; Enterprise revenue mix=Major/Measurement gap (not product gap).
# DIGEST — Gap Analysis

**Core Gap Thesis**
- Gap = "Row B" control plane (self-host, enterprise admin/security console, first-class headless API/CLI) — largely unbuilt by Cursor.
- Current reality: strong bottom-up editor + codebase-aware agent; weak governance, no self-hosting, no production headless surface.
- Work is **additive, not foundational**. Critical path = headless API + enterprise security controls (gate enterprise NRR + disintermediation defense vs Anthropic/OpenAI CLIs).

**MSP (buyer: security-conscious mid-market, 20–2,000 engineers)**
- IN: (1) existing codebase-aware agent/editor; (2) admin console w/ SSO/SAML, RBAC, usage analytics, per-team spend caps; (3) no-training guarantee + SOC 2 Type II + audit logs; (4) model-agnostic switching as configurable policy; (5) supported headless CLI running same agent unattended in CI.
- OUT (defer): air-gapped/on-prem (VPC stands in for v1); broad public API + marketplace/extensions; non-VS-Code editors.

**Effort/Risk (verbatim ratings)**
- Headless API/CLI — Critical, Effort L.
- Enterprise admin/security console — Critical, Effort L–XL.
- Self-hosting/VPC isolation — Major, Effort XL (margin-dilutive).
- Model-agnostic governed switching — Major, Effort M.
- Verified unit economics (post-inference gross margin, enterprise NRR) — Critical for investor not product; Effort S; diligence not build; data could reprice est **$9–10B** valuation.

**v1 Decisions**
- Non-negotiable: codebase-aware agent; SSO/RBAC/analytics/spend caps; no-training + SOC 2 + audit logs; supported headless CLI.
- Cut: air-gapped on-prem; public API platform + extension marketplace; non-VS-Code; multi-region sovereign hosting.
- Gray zone (team call): VPC-only vs single-tenant; CLI-only vs full API; # models certified at launch.

**Framing**
- IDEO: engineer desirability proven; CISO desirability asserted/unvalidated; feasibility risk in self-hosting(XL)+console parity; viability (margin, NRR) open.
- Claim "40% more PRs/engineer, year-one payback" = plausible, unvalidated/unmeasured → instrument + validate.
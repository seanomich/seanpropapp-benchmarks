**DIGEST — Gap Analysis Module**

**Core Judgment:** Vision (24-mo "system of record," zero-latency correlation, consolidated packaging) is overbuilt vs. needed v1. Critical path = single dependency: correlation layer must observe LaunchDarkly flag events without touching evaluation path. Overall gap-close: Medium-High effort, Medium-High risk. Scoped integration project, not platform rebuild.

**MSP Decision:**
- Read-only correlation dashboard, sold ONLY to existing joint Pendo+LaunchDarkly accounts.
- In: API-based event ingestion, single joint dashboard, no flag-eval latency/SDK changes, existing separate licensing/billing kept.
- Out: unified packaging, net-new sales motion, budget consolidation, Pendo write-access to LaunchDarkly targeting, "hyperscaler-grade infra" claim.
- Feasible in 6-9 month window (vs. 24-mo full vision, which fails feasibility at v1).

**Critical Gaps (Effort/Risk):**
- API/SDK non-interference: Effort L. Unclosed = no credible v1; triggers Platform Engineer exodus (JTBD/Discovery), drags VP Engineering + LaunchDarkly ARR. Cannot be deferred.
- Compliance/audit-trail parity: Effort M-L. Unresolved (press release flags as open/"Pendo team to research"). Unclosed = v1 still launches to joint base but blocks regulated-segment expansion.
- Budget/packaging consolidation: Effort S (commercial, not engineering). Forcing prematurely reignites VP Engineering resistance.

**Non-Negotiable v1:** zero measurable latency/API impact; read-only scope; existing joint accounts only; basic audit logging matching current compliance tier.

**Cut from v1:** unified billing/SSO, bundled net-new packaging, multi-region infra claims, agentic API orchestration, full 24-mo vision.

**Gray Zone (unresolved, flag for Early Adopter testing):** real-time vs. daily-batch data freshness requirement; whether any future write-access is ever acceptable given VP Engineering's trust threshold.

**Gap Table:** Zero-latency SDK (Critical/Build); Single system of record (Major/Build-phased); Compliance parity (Critical/Build-Buy); Unified budget (Major/Partner-sales motion).
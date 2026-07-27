**MODULE: Jobs To Be Done — DIGEST**

**Personas (5, JTBD deep-dive):**
- VP Engineering/CTO (Buying Office) — owns largest defensible budget; JTBD: unified system of record for what shipped/how it performed, to defend velocity w/o stitching dashboards.
- CPO/VP Product (Buying Office) — Pendo's existing anchor buyer; central procurement risk = whether budget expands to cover flag spend; JTBD: tie adoption/NPS directly to rollout w/o asking eng.
- Feature Flag Owner (Key User) — LaunchDarkly's primary daily user; JTBD: blast-radius confidence for progressive rollout/kill-switch; largely unaware Pendo exists.
- Product Manager (Key User) — Pendo's core user base; JTBD: rollout status/early usage signal without pinging engineering.
- Platform/Integration Engineer (Agentic/Integration) — emerging programmatic-access risk (OpenFeature, CI/CD, AI-serving); JTBD: stable documented APIs/SDKs, flagging-as-infrastructure.

**Key risk flag (Platform/Integration Engineer):** already has exit ramp via OpenFeature (open-source abstraction) if API quality degrades; roadmap prioritizing unified UI over SDK/API parity accelerates defection, esp. in platform-engineering shops (ICP's weakest-fit segment).

**CRITICAL ASSESSMENT (load-bearing judgment):** Buyer-side JTBD (CTO, CPO) requires deep product-layer integration (flag state joined to analytics), unconfirmed as actual roadmap vs. GTM bundle sold on adjacent budget lines (per TAM module's stated beachhead = packaging/cross-sell). User-side JTBD (Flag Owner, Integration Engineer) skews toward automation/API stability, not a combined UI. **Conclusion: if executed as packaging/cross-sell rather than genuine product integration, deal solves buyer JTBD (procurement simplicity) only, leaves daily user pain + OpenFeature exit option untouched — flagged as the deal's central execution risk.**

**Sources:** HBR JTBD framework; no new external sources this run (builds on ICP/Framing/TAM modules).
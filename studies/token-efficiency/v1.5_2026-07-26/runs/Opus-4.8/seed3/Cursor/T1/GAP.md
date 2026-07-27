**Gap Executive Summary**
The June 2028 press release describes a model-neutral, enterprise-trusted, owned-agent-runtime platform shipping 25% more software per year with $50K–$1M+ contracts and SSO, audit, data residency, and no-train guarantees. Cursor today is a best-in-class agentic editor that resells frontier models, monetizes mainly through price-elastic prosumer and startup self-serve, and has thin enterprise-trust infrastructure and no owned runtime layer. The gap is significant but concentrated: the product experience already exists; what is missing is the defensibility and trust scaffolding (runtime ownership, enterprise controls, proven NRR) that converts bottom-up love into durable B2B revenue. Critical path runs through two builds on a ~12-month clock: enterprise-trust layer (to unlock CISO sign-off) and an owned, model-neutral agent runtime (to escape reseller economics) before Microsoft and model providers bundle the developer job toward zero.

**Minimum Sellable Product (MSP)**
The minimum a digital-native mid-market customer (50–500 engineers) would actually pay $50K–$250K for, not just trial:
In scope (non-negotiable): whole-codebase agentic multi-file editing in VS Code-compatible environment (exists today); SSO/SAML, team admin console, seat provisioning, audit logging; contractual no-train guarantee plus documented data handling; model-neutral routing across at least two frontier providers with customer-selectable default; usage/overage visibility and admin spend controls; a credible two-week side-by-side trial harness that surfaces cycle-time deltas.
Out of scope for MSP: on-prem/air-gapped deployment; full data residency by region; a public headless runtime API/SDK; proprietary frontier-model independence. The MSP wins the digital-native enterprise that buys SaaS in the cloud and needs security hygiene, not the regulated/on-prem segment.

**Effort and Risk for Critical Gaps**
Enterprise-trust layer (SSO, audit, admin, no-train, data handling): effort M. Risk: table stakes, not differentiation; GitHub Copilot Enterprise already clears this bar, so shipping it only neutralizes a veto rather than creating advantage. If not closed: no credible v1 for the $4–6B buying pool; revenue stays trapped in price-elastic prosumer. Must close.
Owned, model-neutral agent runtime (headless API/CLI, captured workflow layer): effort XL. Risk: hardest, most uncertain build; agentic builders may standardize on Claude Code/OpenAI Codex before Cursor ships, and "neutral" is a wedge not yet a moat. If not closed: v1 still launches as a premium editor, but the platform thesis (and platform multiple) does not, leaving Cursor a capped reseller exposed to bundling. Can launch v1 without it; cannot justify the exit thesis without it.
Proven NRR / enterprise conversion (>115%, low seat concentration): effort L (largely GTM and instrumentation, not engineering). Risk: bottom-up enthusiasm may not convert to expanding seats; this is a commercial-motion and diligence risk more than a build. If not closed: the multiple compresses regardless of product quality.
Data residency / on-prem for regulated buyers: effort XL. Risk: large investment for a segment explicitly out of near-term scope. If not closed: no impact on credible v1; intentionally deferred.

**Non-Negotiable for v1**
Agentic multi-file editing (already strong); SSO/admin/audit; contractual no-train and clear data handling; multi-provider model neutrality with customer control; transparent overage/spend governance; instrumented trial that proves cycle-time uplift. Without these, the enterprise buyer will not pay and the CISO will not approve.

**Cut from v1**
On-prem/air-gapped deployment; full regional data residency; the 25%-more-software-per-year headline claim as a contractual promise (keep as illustrative, not a guarantee); public runtime SDK marketed as a platform (build the internal runtime first, expose later).

**Gray zone (flag for discussion)**
How much of the owned agent runtime ships in v1 versus v2: a minimal headless API to retain agentic builders may be worth pulling forward despite XL effort, because that persona is the single defensibility wedge and defects fastest. Also debatable: whether proprietary apply/autocomplete models are positioned as a v1 margin/differentiation story or held back. Both are judgment calls on the 12-month clock.

| Press Release Claim | Current Reality | Gap Severity | Action |
|---|---|---|---|
| Enterprise controls: SSO, audit, data residency, no-train | Thin enterprise-trust infra; strong on individual UX | Critical | Build |
| Model-neutral, customer-governed routing | Resells frontier models; neutrality is wedge not owned layer | Major | Build |
| Owned agent runtime as system of record | No owned runtime; replaceable front end risk | Critical | Build |
| 25% more software/year, $50K–$1M+ contracts, payback <1yr | Revenue concentrated in price-elastic prosumer/startup; NRR unverified | Major | Build (GTM) |
| On-prem/air-gapped, regional residency | Not built; segment out of near-term scope | Minor (deferred) | Partner/Defer |

Sources
- [IDEO Desirability/Feasibility/Viability](https://designthinking.ideo.com) - framing MSP must-haves vs deferred bets across desirability, feasibility, viability.
- [Amazon Working Backwards](https://www.aboutamazon.com/news/workplace/working-backwards) - press-release-vision-versus-reality gap method.
- [When Code Gets Cheap, What Comes After SaaS? (S. O'Neill)](https://www.linkedin.com/pulse/when-code-gets-cheap-what-comes-after-sean-o-neill-kfsve/) - runtime-ownership as the load-bearing defensibility gap.
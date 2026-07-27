# DIGEST: Competitive Landscape

**Scope**
- Target market = CLM + AI-assisted negotiation/redline tooling, mid-market + enterprise commercial agreements; NOT e-signature.

**Vendor competitors (type / ACV / key weakness)**
- Ironclad (Direct): AI-native CLM, redline review; $50–150K ACV; impl-heavy, no signature distribution.
- Icertis (Direct/Adjacent): procurement/obligation depth; $250K+; over-engineered for mid-market sales paper.
- Spotdraft/Lexion (Direct): fast Word/email-native AI CLM; $20–60K; weak enterprise scale/brand.
- Harvey/Legora (Adjacent): frontier-LLM legal reasoning; $100–300/user/mo; not system of record, no playbook enforcement.
- Sirion/Agiloft (Adjacent): configurable CLM; dated UX, narrow negotiation depth.
- **Microsoft 365 Copilot (Emerging, MOST DANGEROUS)**: AI redlining embedded in Word, zero switching cost; ~$30/user/mo bundled; no playbook governance/audit/corpus today.
- DocuSign A (current, no Workspace): 1.6M base; system of record; thin pre-signing; NRR drifting ~100%.
- DocuSign B (Workspace realized): velocity-plus-trust — AI redline vs owned playbook, cross-doc corpus, clause-level APIs; must win integration/API vs Word/Copilot.

**Non-vendor threats**
- GenAI custom dev: Low-Medium — thin top layer cheap; defensible platform = 12–24mo, not worth it for non-software buyer.
- Agentic tools: Low near-term / Medium rising — if Workspace is UI-only, agents leak corpus moat to whoever owns the API.

**JUDGMENTS (binding)**
- Vulnerable/commoditizing: redline-suggestion UI (pricing pressure <12mo, Copilot-driven), clause summarization, first-draft gen.
- Hard to replicate (accumulated, not coded): (a) cross-customer corpus + approved-position history; (b) signature+identity+obligation as one auditable SoR; (c) explainable playbook governance GC trusts; (d) integration ecosystem.
- Threat velocity: feature commoditizes near-term; platform/SoR replacement 2–3+ yrs, unlikely for non-technical buyers. Don't conflate.

**Position**
- Right to win = "trusted SoR where negotiated corpus + binding signature live together," NOT best redline UI.
- Biggest gap: negotiation happens in Word; Microsoft zero-switching-cost embedding = central threat; no proven explainable AI, no validated cross-sell attach benchmark.
- Beachhead: mid-market (200–2,000 employees), warm IAM distribution, est $600–900M pool, low CAC.
- **THE ONE THING**: ship clause-level read/write + playbook/event APIs on owned corpus with explainable AI → be the trusted data/governance layer agents and Word plug into. Moat = corpus, trust, API surface.
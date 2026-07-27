**DIGEST — Unit Economics Module**

**Value Pools (persona-split, per JTBD/Moat)**
- VP Eng/CTO, Security/Platform Eng: value = risk elimination + approval-cycle compression (illustrative Raj Patel quote: 6mo→1qtr compliance approval — hypothetical, unvalidated). Enterprise value = risk-adjusted deal-unlock.
- Individual SW Engineer: value = cycle-time cut on multi-file changes ("same-day vs hours" — unvalidated). Productivity value being commoditized by free/cheap CLIs (Claude Code, Codex CLI) per Moat Power scores.

**Cost to Serve** (indicative/unverified — Anysphere actual COGS not provided)
- Largest variable cost: foundation model API pass-through (Anthropic/OpenAI), scales with usage overage; exposed to Code Cost Curve dynamic.
- Custom Tab-model training/inference: fixed-ish, differentiator.
- Codebase indexing/RAG: scales with seats + repo size.
- Compliance certification (SOC2-equiv, residency): new fixed cost, 6-12mo external gate (Gap Analysis).
- Enterprise support/onboarding: scales with logo count, not usage.
- Unknowns flagged: API cost/user, committed cert spend/timeline, support cost ratio by tier.

**Pricing Decision**
- Keep per-seat Pro/Business fee unchanged (proven, low-CAC).
- ADD new **governance platform fee** for Enterprise, priced by audited surface area/org size band, not seats. Buy-vs-build defensible: DIY compliance layer = 12-24mo internal effort (Gap Analysis).
- Usage-based overage on premium calls unchanged.

**Pricing Benchmark**: Cursor Pro $20 (~2x Copilot Individual ~$10; above JetBrains ~$10-20); Business $40 (~2x Copilot Business ~$19). Enterprise: Copilot Enterprise ~$39/user/mo (bundles MS compliance) — Cursor Enterprise should price at parity, NOT premium, until certification ships; re-rate to premium only once governance proven.

**Scenario Table (net-new Enterprise ARR only)**
| Scenario | ACV | 10 cust | 25 cust | 50 cust |
|---|---|---|---|---|
| Conservative | $30K | $300K | $750K | $1.5M |
| Base | $75K | $750K | $1.875M | $3.75M |
| Optimistic | $150K | $1.5M | $3.75M | $7.5M |
Optimistic = cert on-schedule + governance premium earned; Conservative = Copilot Enterprise price-anchors + cert slips >12mo.

**Migration**: No repricing existing Pro/Business. Governance fee = Enterprise-only add-on/upsell, not tier replacement. Grandfather current Business rates; opt-in upgrade once SSO/audit/residency ship (Gap Analysis MSP scope) — no pricing cliff.

**Open Questions (7)**: API cost/user by tier; actual cert spend/timeline; current Enterprise vs self-serve ARR split; NRR/churn by tier; distinct "AI governance" budget line vs cannibalization (Say/Do gap risk); Copilot Enterprise street vs list price; Agentic/Integration Developer willingness to pay governance premium.
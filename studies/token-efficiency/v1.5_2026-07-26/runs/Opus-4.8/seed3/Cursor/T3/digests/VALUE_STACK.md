# DIGEST: Value Stack

**Frame:** Layered view of value creation/capture serving Cursor's ICP, cloud→models→editor→enterprise.

**Market figures (verbatim):**
- End-customer spend: est $300–600/dev/yr
- Addressable enterprise budget pool: est $6–9B
- DIY/Internal IT captures: 70–80% of raw generation value (never reproduces loved flow)
- Code Cost Curve: cost to produce equivalent code halves ~every 12 months

**Layer roles / 24-mo outlook:**
- End customer (eng orgs <2,000): Buyer; Holds
- Internal IT/DIY: Threat/substitute; Winner (cheaper to DIY)
- Focused Application (agentic editor) = Cursor today; Pressured
- System of Record (governed surface) = Cursor's target; Winner if built; Not yet captured
- System of Context (edit-acceptance data) = latent asset; Winner if owned; Underexploited
- Foundation Models (Anthropic, OpenAI): Supplier+rival; Winner; integrating upward via Claude Code & Codex
- Cloud infra (AWS/Azure/GCP): Supplier; Holds

**DECISIONS / JUDGMENTS (binding):**
- Cursor today = Focused Application; target = System of Record + System of Context.
- Explicitly NOT Vertical SaaS with a real moat — rents intelligence it doesn't own.
- VS Code fork is not the moat.
- Commoditizing: autocomplete, single/multi-file edits, chat-over-codebase, editor shell.
- More valuable: edit-acceptance telemetry, enterprise trust infra (zero-retention, SSO/SCIM, SOC 2, sovereign deploy), velocity audit trail, versioned agent/CLI surface.
- Three required moats: (1) owned/fine-tuned models on edit-acceptance data, (2) enterprise/sovereign deployment, (3) sticky agent/CLI surface.
- Pricing pressure on $300–600/dev/yr plausible within 12 months; value prop materially weaker by 24 months without the three moats.
- Minimum v1 ship-first: governed enterprise tier (deployment + audit + admin analytics) + documented agent/CLI endpoint. Owned models = longest/least-certain pole, must NOT gate v1.

**Winners/Losers (1–3 yr):** Win — foundation-model owners, cloud infra (Jevons), enterprises owning governance/data/trust, DIY for commodity gen. Lose — pure editor/autocomplete layers (Copilot bundled autocomplete + unevolved Cursor); junior/mid-level dev labor pool (genuine near-term displacement, not soft-pedaled; Jevons may reverse longer term).

**Jevons:** Efficiency↑→total code/tool demand↑ sharply. Cursor = commodity-pressure today (substitutable surface, rented intelligence); moves to surplus-capture only via non-substitutable assets (dataset, governance/audit, embedded pipeline) raising switching costs.
**MODULE: Value Stack**

**Layers (pre-AI-native baseline → current):**
- End Customer: engineering orgs, est $7-13B/yr TAM (Market Sizing) → **Winner** (falling cost/unit shipped)
- Focused Applications (Cursor's layer): est $500M-1B ARR category-wide (directional, unverified) → Holds short-term, **at risk 24mo+**
- System of Record: GitHub/Microsoft (source control, bundles Copilot default), Atlassian (issue tracking) → **Winner** (distribution moat)
- Commodity Application SaaS (autocomplete-only, e.g., JetBrains AI Assistant, basic Copilot) → **Loser**, shrinking
- Horizontal Platforms/APIs → Holds, N/A pass-through
- Foundation Models: OpenAI, Anthropic, Google (capture inference margin) → **Winner**
- Cloud Infra: AWS, Azure, GCP (capture compute regardless of tooling winner) → **Winner**

**Cursor's position:** Focused Application only — not System of Record, not defensible Vertical SaaS. Rents models from suppliers (OpenAI/Anthropic/Google) who can build competing UX (Claude Code, Codex CLI). No governance/audit layer yet → no "System of Context" claim.

**Code Cost Curve** (source: "When Code Gets Cheap" LinkedIn article): cost to produce equivalent code halves ~every 12 months.
- Commoditizing: autocomplete, boilerplate, basic multi-file agentic editing (Cursor's Tab/Composer).
- Appreciating: trust/governance (audit trails, SOC2 Type II, VPC/on-prem), org habit lock-in, cross-repo institutional memory — **none shipped today** (Gap Analysis).
- Timeline: 12mo = autocomplete fully commoditized; 24mo = model-lab CLIs plausibly replicate Cursor's agentic UX sans IDE (Medium-to-High threat, Competitive Landscape); 24-36mo = unshipped SOC2/VPC/audit narrows Cursor to "convenience wrapper" vs. Microsoft's owned distribution.

**Winners/Losers (1-3yr):** Winners = foundation model providers, Microsoft/GitHub, engineering orgs. Losers = autocomplete-only tools; longer-term junior/mid-level eng headcount (near-term displacement risk, partially offset by Jevons demand expansion 3+yr).

**Decision:** Cursor must ship SOC2 Type II + audit infrastructure (per Gap Analysis) before Microsoft/Anthropic bundle equivalent trust features.

**Jevons Paradox** (Wikipedia def.): total software/tooling demand rising as code gets cheaper. Cursor sits near commodity-pressure end — differentiator reproducible by its own suppliers. Surplus capture requires owning governance/audit, habit lock-in, cross-team context.
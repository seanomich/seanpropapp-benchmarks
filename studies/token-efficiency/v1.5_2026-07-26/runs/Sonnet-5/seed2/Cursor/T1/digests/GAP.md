**DIGEST: Gap Analysis**

**Overall Gap:** Large, not fantastical. Agentic multi-file editing + model-agnostic UX = already TRUE today. Governance layer (SSO, audit trail, on-prem), first-party CLI/API, regulated-segment traction = aspirational, zero paying reference customers. Critical path = governance, not product polish. Window: 12-24 months before Microsoft bundling / Anthropic/OpenAI first-party CLIs close it.

**MSP (Minimum Sellable Product):** Agentic Composer + model routing (shipping) + basic SSO/SAML + queryable audit log of AI-generated changes. Sufficient to win mid-market (200+ dev) renewal deals vs. Copilot — buying trigger is "governed AI spend," not on-prem parity. Full on-prem, dedicated CLI/API, formal certs (SOC 2 Type II, FedRAMP-equivalent) NOT required for MSP; gate only the $2-4B Low-accessibility regulated segment, not the $8-12B mid-market SAM.

**Effort/Risk by gap:**
- Basic SSO/audit log — Effort M; risk: scope creep into full compliance; skip = deals stall at security review. NON-NEGOTIABLE.
- First-party CLI/API — Effort L; risk: legitimizes bypass path (Claude Code, Codex CLI); skip = Agentic Tool Builder persona defects, but v1 still sells to other 4 personas.
- On-prem/regulated — Effort XL; risk: multi-quarter diversion for small segment; DEFERRED to v2/v3.
- Model-cost margin insulation — Effort L; risk: no viable substitute model exists; doesn't block launch.

**v1 Cut:** full on-prem, formal certs, dedicated CLI/API, fine-grained per-repo governance.
**Gray zone (needs leadership call):** thin read-only API in v1; second-model relationship before/after governance ships.

**Gap Table severities:** Audit/logging = Critical/Build; SSO "15-min security review" = Critical/Build; regulated/on-prem traction = Major/Build v2-v3 or Partner; unified routing/cost control = Minor/Build; lab lock-in = None.
**DIGEST: Moat Deep Dive**

**Framework:** Hamilton Helmer's 7 Powers (1–5 scale)

**Defensibility verdict:** Cursor holds zero Powers ≥ 3. 18-month gate closure window = defensibility deadline, not roadmap ambition. Two unshipped architectural gates: stateful org-specific indexing, private VPC deployment.

**Power scores:**
- Counter-Positioning: 2 → (Copilot Enterprise proves incumbents can compete directly; cannibalization constraint insufficient to block hyperscalers)
- Switching Costs: 2 ↑ (near-zero today; stateful org-specific indexing = sole path to durable switching costs; 18-month gate)
- Scale Economics: 2 ↓ (est $100M+ ARR; model inference COGS est 20–40%; Code Cost Curve continuously erodes scale advantage; competitors access identical API pricing)
- Branding: 2 → (ICP fit 5/5; compliance certification absent; "bet your compliance posture" unanswerable in current product state)
- Network Effects: 1 ↑ (stateless; no cross-client data effects; entirely conditional on stateful indexing shipping)
- Cornered Resource: 1 ↓ (OpenAI Windsurf acquisition 2025 converts primary supplier to structural competitor)
- Process Power: 1 ↑ (no SOC 2 Type II, private VPC, audit logs, signed DPA; Tabnine holds regulated enterprise today; 9–12 month compliance cycle independent of engineering execution)

**DIY:**
- Functional prototype: 90 days; production reliability: 18–24 months
- Org code graph: not yet replicable (roadmap only)

**Riskiest assumptions:**
1. CTOs pay $40+/user/month vs M365-bundled Copilot at near-zero marginal cost — CTO WTP at $500K+ is central unvalidated assumption in $9B valuation thesis
2. Stateful indexing ships ≤18 months without destroying gross margin
3. OpenAI maintains arms-length API pricing post-Windsurf — credibility: LOW; commercial incentive to preference Windsurf is structural, explicit, and already in motion
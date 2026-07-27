# DIGEST: Gap Analysis

## Current State
- Cursor: 70–80% MSP-ready (strong prosumer, multi-model; lacks enterprise, APIs, observability)
- Feature parity: 85–90% vs Copilot (acceptable; workspace actions, advanced debugging deferred)

## Minimum Sellable Product (v1)
**Non-Negotiable:**
- Multi-model switching (Claude + GPT-4 seamless in-IDE)
- Team provisioning SSO + usage reporting
- **Proven 15–20% cost savings** (not 20–30%; requires observability validation)
- Team pricing: $18/dev/month, scope 5–300 engineers
- Stable Claude/OpenAI API integration

**Defer to v1.5–v2:** SOC 2/HIPAA/FedRAMP, agentic APIs, advanced codebase retrieval, enterprise role-based access

## Critical Path (6–10 weeks total)
| Gap | Current | Action | Effort | Timeline |
|-----|---------|--------|--------|----------|
| Cost savings claim unvalidated | Individual data only | Build observability + 3–5 team pilots | M | 6–8 wks |
| No team SSO/audit | Basic tier only | Ship SSO + usage reporting | M | 4–6 wks |
| Enterprise certs absent | None | Defer; pre-announce roadmap | XL | v1.5 (9–15 mo) |
| No agentic infrastructure | IDE-only | Defer design-phase work; commit API spec by Q3 2025, alpha Q2 2026 | L-M | v2 (18+ mo) |

## Key Decisions
- **v1 success metric:** Proven 15–20% team-scale cost savings + SSO (non-negotiable for mid-market)
- **Existential bet:** Agents will reach 30%+ adoption in 24–36 months. Ship API platform before then or lose positioning to raw LLM APIs.
- **Launch target:** Q4 2024 with core MSP; enterprise compliance 12+ months later
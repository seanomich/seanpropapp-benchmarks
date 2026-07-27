**GAP ANALYSIS DIGEST**

**Figures**
- Current ARR: $500M (PLG-driven)
- Press release target: $2.5–4B ARR, 50,000+ enterprise teams, June 2028
- Implied current teams: 10,000–15,000 at $20–40/user/month
- Regulated TAM unlocked by enterprise controls: $3–4B
- PLG ceiling without enterprise controls: $1–1.5B ARR (hard cap)
- Field sales threshold: do not staff until 5+ enterprise closes
- Procurement block: no IT/Security approval above $50K without SSO + audit logs + SOC 2
- Deal cycle extension without benchmarks: 60–90 days
- Enterprise ACV target range: $200K–2M+

**Critical Path (two concurrent builds)**
1. Enterprise data controls — audit logs, data residency, SOC 2 Type II; effort L; 6–12 months; scope creep to on-prem = XL, delays 6–12 months
2. Background Agent production reliability — effort XL; 12–18 months; risk: Anthropic/OpenAI ship first

**MSP: In vs. Out**

| In (v1) | Out (v1) |
|---|---|
| Multi-file Composer + full codebase indexing | Background Agent at scale |
| SSO (SAML/OKTA) | On-prem inference |
| SOC 2 Type II | Consumption-based pricing |
| Admin dashboard + seat management | CI/CD integration |
| Audit logs (user actions, model invocations) | Field sales headcount |
| Data residency (US + EU) | Independent benchmarks (parallel, not gate) |
| Enterprise MSA + DPA | |
| 30-day pilot with throughput report | |

**DFV Status**
- Desirability: resolved (PLG PMF)
- Feasibility: open (enterprise infra, 12-month question)
- Viability: open ($200K–2M+ ACV deal economics)

**Gray Zone — Leadership Calls Required**
1. Enterprise model selection (Anthropic vs. OpenAI): reduces lock-in objection; adds orchestration complexity
2. Build vs. buy SOC 2 security review workflow: buy = faster; build = cheaper at scale

**Decision: Field Sales**
Do not hire until MSP closes 5+ enterprise accounts via PLG-converted or inbound deals.
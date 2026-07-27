# DIGEST: Gap Analysis

## FIGURES & CONSTRAINTS
- **TAM:** SMB/startup $200–350M | Enterprise $100–150M | AI/ML agents $50–100M
- **Timeline:** SSO + audit Q2 2026 | Partnerships EOY 2025 | API validation Q4 2026
- **Velocity target:** 20%+ over 90d, sustained 60%+ of power users thereafter
- **Competitive window:** 18 months (before VS Code parity)
- **API SLA:** 99% uptime, <100ms latency | 12-month deprecation policy

## CRITICAL DECISIONS
1. **SMB/startup MSP viable today** (exists: velocity + multi-file indexing + freemium $2k/$20mo)
2. **Enterprise blocked without SSO + audit** (non-starter for POC)
3. **Agent builders default to Continue.dev** if no stable code API
4. **Commodity risk if no exclusivity:** 18-month competitive collapse
5. **Ship minimal audit only** (logs + identity + timestamp Q2 2026); defer RBAC to v2

## EFFORT & RISK
| Gap | Effort | Blocker Risk | Mitigation |
|---|---|---|---|
| SSO + audit logs | 5–6 mo | Under-scoped audit = support burden; RBAC scope creep delays 12mo | Minimal viable audit Q2 2026; v2 enhancement |
| Agentic API MVP | 6–8 mo | Wrong shape kills adoption | Validate with 5+ beta partners before GA; ship Q4 2026 only if confirmed |
| Exclusive partnerships | 1–2 mo | Providers resist; native IDEs erode 12–18mo | Preferred-partner deal EOY 2025 + customer optionality clause |
| Velocity validation | 3 mo | <90d claims insufficient | 20+ deep studies (>60d, >2k edits); target 60%+ sustain by Q3 2026 |

## NON-NEGOTIABLE v1
- Velocity 20%+ validated 90+ days
- Multi-file indexing
- Freemium tier
- SOC2 Type II

## CUT FROM v1
FedRAMP → v1.5 (2027) | Fine-tuning/custom models | Complex governance | Languages beyond top 5 (Python, JS, TS, Go, Java) | Deep CI/CD integration
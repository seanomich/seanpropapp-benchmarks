# DIGEST: Competitive Landscape

## Competitors & Pricing
| Competitor | Pricing | Core Weakness |
|---|---|---|
| GitHub Copilot | Free (limited), $10/mo | Model lock-in; weaker multi-file context |
| JetBrains AI | $15-25/dev enterprise | High cost; fragmented across IDEs |
| Claude Code | Free (10 calls/day), $20/mo | Not true IDE; context fragmentation |
| Cursor (Current) | Free (limited), $20/mo Pro, $3-5K/seat enterprise | **No SOC 2/HIPAA/governance; no APIs; no workspace controls** |
| Cursor (Full Realized) | $100-300/dev/year enterprise tier | Requires governance/compliance pivot |

## Competitive Position

**Cursor's advantage:** VSCode incumbency + unmatched multi-file context latency.

**Biggest gap:** Enterprise governance (audit logs, data residency, workspace controls, programmatic APIs) = **blocking gatekeeper for regulated/large enterprises.**

**Beachhead:** Series B-D startups (SaaS/fintech/healthtech) with hiring constraints, high velocity, procurement autonomy.

## DIY Threat (Medium-High, 12-36 months)
- Cost collapsed: $30-75K for credible alternative in 6-8 weeks
- Replicable at: **70-80% Cursor quality, 30-50% cost**
- Timeline: **12-18 months** (existing DevOps team); 24-36 months (from scratch)
- Vulnerable: Code completion, code review, junior onboarding (commodity work)
- Hard to replicate: Cursor's speed profile, model optimization depth

## Agentic Threat (Medium, 18-36 months)
- Most vulnerable: Routine maintenance, boilerplate, tests
- Likely ownership: **30-50% of routine work by 2027-2028** (not replacement)
- Cursor shifts from "write faster" → "review agent output"
- Timeline for meaningful displacement: **24-36 months** (junior-heavy); 36+ months (architecture-heavy)

## Strategic Imperative
**Both threats are parallel, reinforcing.** Cursor's only durable moat: make coding so much faster that switching costs remain high despite low replication costs. Requires: (1) model optimization for speed/accuracy, (2) governance/compliance unlock, (3) agentic workflow integration.

**Failure mode:** If GitHub Copilot matches Cursor's speed (12-18 months) or agents >40% viable, velocity advantage evaporates.
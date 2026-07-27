# DIGEST: Ideal Customer Profile

## Target Segment
- **Org**: Mid-market to enterprise B2B SaaS, 100–5K+ employees, Series B+
- **Geography**: North America, Western Europe
- **Critical criteria**: Established, collaborating product & engineering orgs
- **Trigger events**: Scaling (>10 engineers), rising deployment incidents, diverging product/eng KPIs, regulatory requirements
- **Budget control**: VP Eng/CTO (60% acquisition), VP Product co-sponsor, Finance consolidation driver

## Personas & Platform Fit

| Role | Influence | LaunchDarkly | Pendo | Notes |
|---|---|---|---|---|
| VP Eng/CTO | High | **5** | 5* | Primary budget holder; Pendo fit contingent on deployment-adoption integration |
| VP Product/CPO | High | 5* | **5** | Pendo primary; co-sponsors LaunchDarkly when tied to product metrics |
| Senior PM/Director | Medium | 4* | **4** | Pendo daily user; LaunchDarkly for safe testing |
| Senior Eng/Eng Manager | Medium | **4** | 4* | LaunchDarkly primary; secondary Pendo unless analytics inform engineering |
| Platform/DevOps Lead | Medium | **4** | 3 | LaunchDarkly integrator; Pendo weak without CI/CD features |
| Finance/Procurement | Medium | — | **2** | Advisory; consolidation driver, not feature user |

## Critical Gaps (Must Address)

1. **DevOps/Platform as distinct budget holder** — LaunchDarkly funded from infrastructure budget (not R&D); Pendo absent; no CI/CD integrations; cross-sell blocked without platform engineering features

2. **Product Operations (Enterprise-scale)** — Dedicated teams own adoption metrics as primary Pendo buyers *independent of CPO approval*; currently embedded in "VP Product" persona

3. **Integration engineers/agentic programmers** — Key adopters as feature management becomes GitOps-driven; Pendo API parity with LaunchDarkly critical to net adoption; fit 3–4 (contingent on post-acquisition alignment)
# JTBD DIGEST

## Personas & Budgets
- **VP Engineering/CTO**: $500K–750K; controls release governance, infrastructure decisions (highest-impact buyer)
- **VP Product/Director of PM**: Bridges product/engineering analytics; distinct feature-impact use case
- **Head of DevOps/Platform Engineering**: Daily power user; $150K–300K platform budgets; owns 50+ concurrent rollout orchestration
- **Senior PM/Analytics Lead**: Daily analytics user; directly influences iteration priorities
- **Platform/Integration Engineer**: Critical gate—API coverage determines platform stickiness; fragmentation killer

## Core JTBDs (Verbatim Switching Triggers)
| Persona | Job | Blocker → Trigger |
|---------|-----|-------------------|
| VP Eng | Multi-service deployments: decouple releases from features + audit trails | ⚠ Faster incident recovery, native CI/CD integration, compliance audit automation |
| VP Product | A/B tests: visibility into feature-driven adoption/revenue without engineering wait | ⚠ Single platform; feature impact visible within hours not days; self-serve experiments |
| DevOps | Orchestrate 50+ rollouts via infrastructure-as-code APIs; eliminate manual toil | ⚠ Native CI/CD integration (GitHub Actions, ArgoCD, Jenkins); complete programmatic API coverage |
| Senior PM | Correlate flag states with user behavior, sessions, funnels in one interface | ⚠ Sub-2-minute query-to-insight; native analytics-flag correlation; session replay integration |
| Platform Engineer | Feature flag + analytics APIs; comprehensive coverage; avoid lock-in | ⚠ Open REST/GraphQL APIs (complete feature/analytics/experiment coverage); typed SDKs; published SLAs |

## Critical Judgments
1. **Fundamental tension**: VP Eng = governance problem; VP Product = discovery-velocity problem. Integration succeeds *only if* it reduces friction between them, not a compromise product.
2. **Real integration value** = programmatic APIs + observability-native flag management, *not* UI consolidation.
3. **Without comprehensive APIs + observability integration**: becomes feature-flag vendor with bolted-on analytics—Harness/Split.io retain structural advantage in velocity-obsessed orgs.
4. **Platform Engineer JTBD** is load-bearing: API fragmentation/gaps → custom wrapper scripts → technical debt → switching cost lock-in *without* differentiation.
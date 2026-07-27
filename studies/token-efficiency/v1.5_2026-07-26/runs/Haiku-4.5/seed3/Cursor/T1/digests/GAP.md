**DIGEST: Cursor v1 Readiness**

**CRITICAL DECISIONS**
- Launch gates on 2-3x velocity proof in 2-3 workflows (refactoring, debugging, architecture review); validate within 8-12 weeks
- Pricing: freemium + $20/mo (SMB beachhead; no enterprise v1)
- Platform: VS Code fork v1; native IDE roadmap (JetBrains, standalone) by EOY 2027
- Model: Claude v1-v2; GPT-4 testing; Llama 3.1+ by v2
- Enterprise compliance (SOC2, audit): deferred to mid-2029; NOT v1 blocker for SMB

**CUT FROM V1**
- SOC2, audit logging, data policies
- Agentic workflow API (v1.5 post-traction)
- Self-hosted/on-premise
- Proprietary semantic indexing (use VS Code's; proprietary v1.5+)

**CRITICAL GAPS & ACTION**

| Gap | Severity | Mitigation |
|---|---|---|
| Velocity unvalidated | **Critical** | Pilot 15 developers; measure sprint lift by workflow (refactoring 3-4x, debugging 2-3x) within 8-12 weeks |
| SMB bundling lock-in (GitHub Enterprise SSO/CI/CD) | **Major** | Pilot 5-8 teams; measure switch friction; if >40% cite lock-in, re-price or tighten GitHub integration v1.1 |
| Platform resilience: fork vs. Microsoft Copilot parity | **Critical** | Publish native IDE roadmap 6 months; pilot fork-agnostic (100-200 early adopters) by EOY 2027; SAM risk 30-40% contraction if fork fails |
| Model concentration (Claude API pricing/availability) | **Medium** | Abstraction layer; GPT-4 testing; Llama 3.1+ baseline |

**REVENUE THESIS**
- v1: SMB + individuals; $40/user/mo conversion proof required
- Enterprise expansion: 18-24 months downstream (compliance + fork resilience gate)
- Differentiation: multi-turn agent reasoning vs. Copilot single-line completions
- Confidence: Medium-High (beachhead) | Medium (SMB scale) | Low (enterprise moat without semantic IP/agentic API/trust layer)

**NON-NEGOTIABLE V1**
- Multi-turn reasoning | 2-3x velocity proof (measurement-anchored) | GitHub integration | Usage telemetry
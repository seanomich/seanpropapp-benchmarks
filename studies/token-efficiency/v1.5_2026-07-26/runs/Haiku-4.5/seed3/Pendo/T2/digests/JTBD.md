# DIGEST: Jobs To Be Done — Proposition Analysis

## Personas & Budget Control
- **VP/Senior Director of Product** (H): $150K–$400K analytics budget | primary: adoption impact measurement + rollout gating
- **VP/Head of Engineering** (H): $500K–$1.2M flagging infrastructure budget | primary: safe deployment without regressions
- **Director of Platform Engineering** (M-H): high technical influence on flag API/observability/performance
- **Senior Product Manager** (M): daily power user | flag + analytics workflow integration
- **Platform/DevOps Engineer** (M): increasingly requires programmatic flag eval + adoption telemetry for CI/CD automation

## Primary JTBDs & Switching Triggers
| Persona | JTBD | Trigger |
|---------|------|---------|
| VP/Product | Segment testing → measure adoption impact | Real-time analytics tied to flag decisions |
| VP/Engineering | Safe rollout → maintain deployment velocity | Unified platform: flags + deployment pipelines + production metrics |
| Director/Platform | Clean APIs, low-latency, observability → scale without degradation | Unified platform with built-in telemetry, minimal overhead |
| Senior PM | Instant adoption visibility → iterate quickly | Tight flag-analytics coupling, causation immediately obvious |
| Platform/DevOps | Programmatic flag eval + adoption signals → automate expansions | APIs with safety signals + autonomous recommendations (e.g., "expand—meets threshold") |

## Critical Strategic Judgments
- **Agentic disruption**: Platform/DevOps will demand programmatic flag health signals + autonomous expansion recommendations within 12 months; if LaunchDarkly lacks adoption telemetry APIs, Harness/GitHub Actions displace it in DevOps-heavy orgs.
- **Tension**: VP/Product needs analytics (Pendo's job); VP/Engineering needs safety (LaunchDarkly's job).
- **Defensibility requires**: Deep integration such that bundled platform economically irrational to separate.
- **Risk threshold**: If best-of-breed (Mixpanel + LaunchDarkly) remains viable independently, switching costs stay low.
- **Execution bar**: Combined flag-to-analytics integration must demonstrably exceed all standalone alternatives in speed + customization, else Pendo loses personas to dedicated tooling.
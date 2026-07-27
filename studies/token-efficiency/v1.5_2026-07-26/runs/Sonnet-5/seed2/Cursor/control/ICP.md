**ICP Definition**

Ideal target: software-driven organizations (50 to 2,000+ engineers) running VS Code-compatible or editor-agnostic workflows, concentrated in North America and Europe, not locked into a Microsoft Enterprise Agreement bundling Copilot at near-zero marginal cost. Highest-fit sub-segment per TAM analysis: mid-market/scale-up engineering orgs (50-500 eng, $4.2B pool, High accessibility) and unbundled enterprise accounts (500+ eng, $7.2B pool, Medium accessibility).

Trigger events: new VP Engineering/CTO mandate to cut cycle time or headcount cost per feature shipped; a funding round or cost-efficiency push forcing "do more with fewer engineers"; expiring GitHub Copilot or JetBrains contract creating a re-evaluation window; competitive pressure after a rival ships faster using agentic tooling.

Budget holder: VP Engineering or CTO for enterprise and mid-market (tooling line item inside engineering opex); individual developer for prosumer (self-expensed, often later consolidated into a team plan).

**Personas Table**

| Persona (Role, Buy Influence) | Key Jobs & Pain Points | Cursor Fit (1-5) |
|---|---|---|
| VP Engineering / CTO (Buying Office, H) | Reduce cost-per-feature, retain engineers, justify tooling spend to the board; wary of vendor lock-in and model-cost volatility | 4 - strong ROI narrative, but exposed to Microsoft EA bundling risk shrinking this budget line |
| Engineering Manager / Team Lead (Buying Office/Key User, H) | Owns team velocity metrics, evaluates and expenses tools directly at mid-market scale, needs proof of adoption before enterprise-wide rollout | 5 - closest match to Cursor's actual current land-and-expand motion |
| Senior/Staff Software Engineer (Key User, M) | Wants faster multi-file edits and fewer context switches; skeptical of AI-generated code quality and review overhead | 5 - core daily-use persona; agentic edits directly address stated pain points |
| Platform/DevOps & Integration Engineer (Agentic/Integration User, M) | Wires background agents and CLI agent into CI/CD, evaluates API stability and auditability for autonomous task execution | 3 - capability exists but is less mature than first-party CLI agents (Claude Code, Codex) for pure automation use cases |
| Indie/Prosumer Developer (Key User + self-funded budget holder, L) | Price-sensitive, wants best model access without managing multiple subscriptions; volume driver of the PLG funnel | 4 - strong fit and highest-volume acquisition channel, but most exposed to free-tier competitive undercutting |

**Agentic Tool Builder relevance (12 months):** as background agents and CLI agents mature, a persona building automated workflows on top of Cursor (rather than editing code interactively) becomes plausible but is not yet a distinct buying center. Expect this to remain a sub-mode of the Platform/DevOps persona through 2026 rather than a standalone budget holder, since Anthropic's Claude Code and OpenAI's Codex CLI compete for this exact use case with direct model access and no IDE markup.

**Who Are We Missing?**

Two segments are underweighted. First, IT security/procurement reviewers, who can block enterprise rollout over code-exfiltration and model-training-data concerns regardless of engineer enthusiasm; this is a real adoption blocker not captured above. Second, JetBrains-heavy organizations (common in enterprise Java/Kotlin/regulated shops) are structurally underserved by a VS Code fork and may be systematically excluded from the ICP rather than simply "harder to reach."

**Sources**
- [GitHub Copilot Business](https://github.com/features/copilot) - reference for incumbent bundling threat framing (marketing source, treated with skepticism)
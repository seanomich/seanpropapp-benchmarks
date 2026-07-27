**ICP Definition**

Ideal target: software organizations of 20-500+ engineers already standardized on VS Code, shipping on a fast release cadence (weekly+), in sectors where developer velocity is a direct P&L lever (fintech, e-commerce, SaaS, gaming). Mid-market (est $3-4B TAM segment, the largest pool per Market Sizing) is the priority tier; startup/scale-up (est $2-3B) is the growth engine; individual/Pro (est $1.5-2B) is the top-of-funnel wedge; regulated enterprise (est $1.5-2B) carries the highest ACV but lowest near-term accessibility.

Trigger events: a security incident or delivery slowdown prompting a formal AI-coding-tool evaluation; a competitor or portfolio peer publicizing productivity gains from Cursor or Copilot; a new VP Eng/CTO resetting the tooling stack; a GitHub Copilot Enterprise renewal opening a switching window.

Budget holder: VP Engineering or CTO controls team-wide licenses; individual developers self-serve on personal/team cards below procurement thresholds (the lower-friction PLG path identified in Market Sizing).

**Personas Table**

| Persona (Role, Buy Influence H/M/L) | Key Jobs & Pain Points | Cursor Fit (1-5) |
|---|---|---|
| VP Eng/CTO, Mid-market (Buying Office, H) | Cut cycle time, justify AI tooling spend to leadership; pain: tool sprawl, security review friction, unproven ROI attribution | 4 - strong ROI story, needs SOC2/enterprise controls maturity |
| Founding CTO, Startup/scale-up (Buying Office, H) | Ship fast with a small team, maximize output per engineer; pain: investor budget scrutiny, switching cost from status quo | 5 - strongest fit; self-serve-to-team path is frictionless |
| Professional Developer, Individual/Pro PLG (Key User, M) | Personal productivity via autocomplete/agent quality; pain: usage-based pricing unpredictability, model quality variance | 5 - core wedge; Tab/Composer differentiation most felt here |
| Platform Eng/CISO, Regulated Enterprise (Buying Office gatekeeper, M) | Data governance, on-prem/air-gapped requirements, third-party LLM vendor risk | 2 - weak; on-prem limitations already excluded from SAM |
| Staff/Senior Engineer, all segments (Key User, M) | Maintain code quality/velocity, review AI-generated multi-file changes | 4 - agent mode addresses the pain; trust in agentic edits still developing |
| AI Platform/Tooling Engineer (Agentic/Integration User, L-M) | Embed coding-agent workflows into CI/CD and internal tooling | 2 - Cursor's programmatic API surface is thin vs. model-native CLIs |

Agentic Tool Builder relevance (12-month view): as Anthropic and OpenAI ship native CLI agents (Claude Code, Codex CLI) with open APIs, engineers wiring autonomous coding agents directly into pipelines, rather than using an IDE, could bypass Cursor's UI-centric value proposition. This is an emerging risk, not yet dominant: most orgs still prefer IDE-integrated, human-in-the-loop review. Worth monitoring CI/CD-embedded agent adoption over the next 12 months rather than treating it as settled.

**Who Are We Missing?**

Two assumptions deserve scrutiny. First, the ICP assumes a durable "buying office" for coding tools; if model providers bundle IDE-equivalent functionality into model subscriptions, the tooling line item could disappear, folded into existing AI spend rather than a separate procurement decision. Second, the TAM's "27-30M professional developers" base excludes non-professional "vibe coders" (indie builders shipping apps via AI with minimal traditional coding background), a fast-growing, likely underpriced adjacency not captured in Market Sizing. Also missing: QA/SDET and data-science personas using notebook-based workflows adjacent to core IDE use, and an "IT/tooling standardization" persona above VP Eng who could mandate a single provider-native tool company-wide, overriding individual or team-level preference entirely.
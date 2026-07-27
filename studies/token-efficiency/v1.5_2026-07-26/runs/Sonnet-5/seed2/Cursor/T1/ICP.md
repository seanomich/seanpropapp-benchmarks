**ICP Definition**

Target org: 50-2,000+ engineer software-driven companies (tech, fintech, SaaS) in NA/Europe, VS Code-compatible stacks, already paying for GitHub Copilot or similar, with a centralized DevEx/platform engineering function. Beachhead ICP (SMB/startup, 10-200 devs) is the highest-accessibility segment; mid-market/enterprise (200+) is the largest TAM pool (est $8-12B) and the long-term revenue engine.

Trigger events: Copilot renewal/RFP cycles, new VP Eng/CTO mandating AI-adoption KPIs, post-funding-round tooling budget expansion, competitive pressure to cut cycle time, or a security/compliance push toward on-prem or SSO-gated AI tools.

Budget holder: SMB/startup: VP Eng or CTO directly. Mid-market/enterprise: centralized DevEx/platform engineering team recommends, CTO/CIO or procurement approves as part of a broader developer-tooling line item (frequently the same budget line Copilot already occupies, i.e. buying-office adjacency, not incremental budget).

**Personas Table**

| Persona (Role, Buy Influence) | Key Jobs & Pain Points | Cursor Fit (1-5) |
|---|---|---|
| VP Eng / CTO, Mid-Market & Enterprise (Buying Office, H) | Justify AI tooling ROI to board; standardize on one AI stack; avoid vendor lock-in to a single model lab | 3 - strong product fit, weak enterprise motion (SSO/on-prem still maturing per company context) |
| Head of DevEx / Platform Engineering (Buying Office, H) | Own IDE standardization, security review, seat provisioning; measure adoption/productivity lift | 3 - technically compelling but must defend spend against free/bundled Copilot Enterprise |
| Startup Founder / Eng Lead, SMB (Buying Office, H) | Ship fast with small team; minimize tooling overhead; price-sensitive but high WTP for velocity | 5 - strongest fit; self-serve PLG motion matches this buyer's decision speed |
| Senior/Staff Software Engineer (Key User, M) | Daily coding velocity, multi-file refactors, reduce boilerplate; skeptical of agent reliability on complex codebases | 4 - core product strength (Tab, Composer) directly targets this job |
| Security/Compliance Officer, Regulated segment (Buying Office gatekeeper, M) | Data residency, code exfiltration risk, model-provider dependency (Anthropic/OpenAI subprocessor risk) | 2 - smallest, lowest-accessibility segment per TAM; on-prem/regulated needs still unverified this session |
| Agentic/Integration Engineer - "Agentic Tool Builder" (Agentic/Integration, L-M, rising) | Wire Cursor's agent (Composer) into CI/CD, custom MCP tools, scripted multi-repo workflows | 3 - emergent; Cursor lacks a mature public API/agent-orchestration surface vs. Claude Code/Codex CLI, which are natively agent-first |

The Agentic Tool Builder persona is currently low-influence but rising fast: within 12 months this persona increasingly decides whether teams standardize on Cursor's IDE-embedded agent or a lab-native CLI agent (Claude Code, Codex CLI) for headless/CI use cases, a decision Cursor does not fully control since it depends on the same underlying models.

**Who Are We Missing?**

The persona set assumes engineering buys and uses Cursor; it likely underweights **finance/procurement**, who increasingly scrutinize per-seat AI tool sprawl (Copilot + Cursor + Claude Code stacking) and may force consolidation decisions Cursor doesn't win by default. It also omits the **individual prosumer/freelancer** (largest unit count, $3-5B pool) as a distinct persona: this segment drives top-of-funnel PLG virality into SMB/enterprise but has near-zero switching cost, making it the segment most exposed to free/bundled alternatives (Copilot Free, Windsurf, open-source Cline/Aider). Finally, model-lab-side "channel conflict" is unaddressed as a persona risk: Anthropic and OpenAI's own commercial teams now compete directly for the same enterprise buying-office conversation Cursor needs to win, an adjacency not captured in a customer-only persona table.
## DIGEST: Competitive Landscape

**Vendor competitors (type | target | pricing | key weakness)**
- **GitHub Copilot** (Direct): enterprise/indie devs; $10–39/seat/mo, bundled in GitHub Enterprise; autocomplete heritage, weak agentic/multi-file, commoditized by ubiquity.
- **Windsurf/Codeium** (Direct): mid-market/enterprise; ~$15/seat/mo + custom; distribution gap vs MS, 2025 OpenAI/Google acquisition turmoil destabilized roadmap/trust.
- **Replit** (Adjacent): non-devs/education/"vibe coders"; $20–35/mo + usage; not for large pro codebases, shallow in regulated enterprise.
- **Claude Code / OpenAI Codex CLI** (Emerging — flagged MOST DANGEROUS): pro devs, CI/agentic; usage/API + sub; headless terminal agents own the frontier model + cost base; no editor UX/PLG, terminal-first alienates flow devs.
- **JetBrains AI / Amazon Q / Tabnine** (Niche): IDE/AWS/regulated; $9–30/seat, Tabnine custom; trail on agentic quality, ecosystem-locked. Tabnine = air-gapped/self-hosted niche.
- **Cursor Row A (current)**: indie/startup/digital-native enterprise; $20 Pro, $40 Business/seat; best-in-class in-editor multi-file (Composer/Agent) + PLG; editor-bound, thin governance, no headless API, COGS exposed to model providers.
- **Cursor Row B (future)**: + agentic builders/governed enterprise; seat+usage hybrid, **enterprise ACVs $100K–1M+**; spans editor AND headless/CI, RBAC/audit, proprietary apply/tab models cutting COGS; must out-execute model providers on governance + proprietary models simultaneously.

**Non-vendor threats (12–36mo)**
- In-house AI editor build: **Low–Medium**.
- Autonomous agents (Claude Code, Codex, Devin) routing around editor: **Medium–High** — the genuine structural threat.

**JUDGMENTS (load-bearing)**
- Most vulnerable: editor chat/UX layer + model orchestration (commoditizing).
- Hard to replicate: (1) apply/tab/Composer + retrieval models tuned on millions of edit-accept signals (data flywheel); (2) PLG brand/install base; (3) low-latency multi-file editing at scale; (4) future governance depth. **(1)–(3) eroding, not durable.**
- **Two clocks:** pricing/margin compression = NEAR (<12mo, resale spread compresses); editor-workflow displacement = FAR (2–3yr, uncertain — human-in-loop persists).
- Right to win: in-editor flow-state codebase-aware DX for pro engineers in large codebases.
- Gaps: (1) enterprise governance/RBAC/audit (Copilot/Tabnine lead, where NRR is won); (2) headless execution (ceded to Claude Code/Codex); (3) cost-base control (doesn't own models).
- **Beachhead:** governed digital-native enterprise — convert shadow-IT adoption to governed contracts; highest-return, lowest-CAC; unserved by Cursor itself.
- **The one thing:** own proprietary apply/retrieval models + workflow/governance fabric spanning editor AND headless, fed by edit-accept flywheel. Editor UX alone ≠ moat; must become workflow+data layer ("system of record") that survives outside the editor, not an absorbable feature.
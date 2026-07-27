**Part A - Vendor Competitor Benchmarking**

| Competitor (type) | Target Customer | Value Prop & Differentiator | Pricing Model | Key Weakness |
|---|---|---|---|---|
| GitHub Copilot / Microsoft (Direct, incumbent) | Individual devs to F500 | Distribution: pre-approved in MS/GitHub bundle, wired to CI/CD, SOC2/SSO mature. The default veto-proof choice. | Per-seat ($10–39/user/mo); often bundled into existing enterprise agreements | Editor-plugin paradigm lags Cursor's agentic multi-file UX; product velocity slower; "good enough" not best-in-class. |
| Anthropic Claude Code (Direct + supplier) | Senior engineers, agentic builders | API-native, headless, terminal-first; owns the frontier model; best raw coding capability. | Usage-based (token) + Claude subscription tiers | No GUI/IDE polish for mainstream devs; weaker seat-management/admin; CLI learning curve. |
| OpenAI Codex (Direct + supplier) | Devs in OpenAI ecosystem | Cloud agent + IDE/CLI; model owner captures compute margin and workflow. | Usage + ChatGPT subscription bundling | Newer enterprise admin story; less codebase-context depth than Cursor today. |
| Windsurf (ex-Codeium) (Direct) | Startups, enterprise pilots | Agentic IDE, similar paradigm to Cursor; enterprise/self-host focus. | Per-seat + enterprise | Post-acquisition turmoil (2025 saga) signals consolidation/instability; weaker mindshare. |
| Amazon Q Developer (Adjacent) | AWS-native enterprises | Deep AWS integration, security scanning, IAM-aligned governance. | Per-seat; bundled with AWS spend | Locked to AWS context; weaker general-purpose editing experience. |
| JetBrains AI / Augment / Zed / Aider (Adjacent/Emerging) | IDE loyalists, OSS power users | Augment = large-codebase context; Aider/Zed = open, fast, model-agnostic. | Freemium / per-seat / OSS | Fragmented; sub-scale distribution; niche reach vs Copilot/Cursor. |
| **Cursor A - today (without full AI-native env)** | Prosumer devs, startups, early enterprise | Best-in-class agentic multi-file editing; bottoms-up love (devs expense personally - revealed preference). VS Code fork eases switching. | Per-seat ($20–40) + usage compute | Thin enterprise admin/security; depends on Anthropic/OpenAI models; weak programmatic/MCP surface. |
| **Cursor B - future (AI-native env realized)** | Startup to enterprise org-wide + agentic builders | Composer (owned model) protects margin and reduces supplier dependence; headless/MCP agent surface; mature SSO/SCIM/residency; analytics. Becomes the orchestration layer, not just an IDE. | Seat + usage + potential platform/API monetization | Composer must match frontier quality; competing head-on with suppliers who own distribution and the models. |

**Part B - Non-Vendor Threats (Digital: DIY & Agentic), 12-36 months**

| Threat | Realism rating | Rationale |
|---|---|---|
| Prospect builds own AI IDE with GenAI tools | **Low** | An IDE with deep codebase retrieval, low-latency completion, and agentic editing is a hard, full-time product, not a weekend internal build. No mid-market eng team will out-build Cursor's core; they buy. |
| Autonomous agentic tools replace the buy | **Medium** | The threat is not building a Cursor clone; it is that Claude Code / Codex agents make the IDE layer optional for the agentic-builder workflow, routing spend to the model owner. This is real and growing. |

**Most vulnerable parts of the value prop:** the editing/completion surface itself - it is increasingly commoditized as frontier models improve; any model can do passable completion. The agentic-pipeline use case is most exposed, because Cursor's own suppliers are structurally better positioned (they own the model and the API).

**Genuinely hard to replicate:** (1) the bottoms-up developer habit and brand love (distribution-as-moat, behaviorally proven by personal expensing); (2) codebase indexing/retrieval quality tuned over time; (3) Composer's owned-model economics if it lands; (4) enterprise governance once built (sticky switching cost). None of these is replicable by a prospect's IT team.

**Threat speed - distinguish:** Pricing pressure is here now (12 months): frontier model price cuts and Copilot bundling compress ARPU directly. Full displacement of the IDE category is not credible on a 1-3 year horizon - the durable risk is supplier disintermediation of the agentic workflow, a 12-24 month partial-displacement risk, not an immediate collapse. Do not conflate margin compression (imminent) with category obsolescence (unlikely near-term).

**Part C - Competitive Position Assessment**

**Right to win:** Against vendors, Cursor wins on product velocity and developer desirability - the agentic editing experience genuinely beats Copilot, and bottoms-up adoption gives a land motion incumbents must react to. Against DIY, the right to win is near-total: no prospect rebuilds this. The contested ground is exclusively against the model suppliers (Anthropic, OpenAI), not against IT teams or agents-in-the-abstract.

**Biggest gaps:** (1) Enterprise conversion leg - security/admin/SSO/SCIM maturity lags Copilot's veto-proof bundle status, the single biggest constraint on durable ACV (see ICP and JTBD modules). (2) Supplier dependence - margin and roadmap hostage to Anthropic/OpenAI until Composer proves out. (3) Programmatic/MCP surface - the agentic-builder persona defaults to API-native suppliers, ceding the highest-growth workflow.

**Underserved beachhead:** Cursor already owns the prosumer/startup beachhead. The genuinely underserved adjacency is the org-wide agentic-orchestration layer for mid-market eng teams - a governed, headless, MCP-first surface that no incumbent yet packages with enterprise admin. Owning that converts the bottoms-up base into expanding, defensible ACV.

**The one thing to get right:** As code-authoring commoditizes, Cursor must convert proven developer love into a switching-cost moat the suppliers cannot replicate - meaning owned-model economics (Composer) plus enterprise governance and a first-class agent surface, so the workflow relationship and compute margin stay with Cursor rather than leaking to the model owners. Win the workflow lock-in, or become a thin reseller of someone else's model.

Sources:
- [When Code Gets Cheap, What Comes After SaaS?](https://www.linkedin.com/pulse/when-code-gets-cheap-what-comes-after-saas-sean-o-neill-kfsve/) - Code Cost Curve and moat-after-cheap-code framing for Parts B and C
- [Build vs Buy](https://www.linkedin.com/pulse/build-vs-buy-make-beer-taste-better-sean-o-neill/) - DIY threat realism and bundle pre-emption
- Helmer's 7 Powers: https://7powers.com - switching-cost and counter-positioning lens for defensibility
- GitHub Copilot, Anthropic Claude Code, OpenAI Codex, Amazon Q Developer product pages (marketing material - treated with appropriate skepticism on capability claims)
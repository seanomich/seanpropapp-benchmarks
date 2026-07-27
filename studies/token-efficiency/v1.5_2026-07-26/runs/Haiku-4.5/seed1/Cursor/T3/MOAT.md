Hamilton Helmer's 7 Powers framework identifies seven sources of durable competitive advantage that enable businesses to sustain above-normal returns over time.

**Overall Defensibility Assessment**

Cursor has zero durable competitive powers at level 3 or above. All seven powers score at 2 or below, reflecting a core reality: AI-native coding tools are feature-based, not moat-based. Cursor's positioning—persistent codebase understanding, IDE-native integration, agentic APIs—is differentiated but entirely replicable by well-funded competitors within 12–18 months. Defensibility rests on execution speed and market timing: can Cursor achieve organizational ROI (hiring avoidance + velocity proof points) before Copilot and JetBrains ship indexing and agent orchestration?

| Power | Score | Trend | Assessment |
|---|---|---|---|
| Counter-Positioning | **2** | ↓ | Differs from Copilot (file-level) and JetBrains (IDE-locked) but incompatibility is surface-level. JetBrains could ship indexing + agents in 6–12 months. GitHub could embed in VS Code. Advantage is execution speed, not structural moat. Eroding as competitors invest. |
| Switching Costs | **2** | ↓ | Indexing embeds Cursor in workflow but data is portable; re-indexing takes days, not months. As LLM models commoditize, switching cost erodes. Migration cost trending down as AI tools improve. |
| Cornered Resource | **2** | ↓ | No exclusive data or partnerships. Codebase indexing is algorithmic (semantic search, AST analysis), well-understood, replicable by funded teams. Customers own their code; no proprietary dataset moat. Eroding as competitors allocate resources. |
| Scale Economics | **2** | ↓ | LLM inference is wholesale pricing with no proprietary advantage. Cursor <500K users vs Copilot 100M+. Infrastructure cost drops equally across competitors. No proprietary algorithm drives unit economics improvement. |
| Branding | **1** | → | No organizational trust premium. Recognized in tech communities but not Fortune 500 enterprises. Copilot and JetBrains own enterprise awareness. Cannot command pricing premium within 24 months. |
| Process Power | **1** | → | Enterprise infrastructure absent (SOC 2, audit, RBAC, SSO, VPC). 18–24 month catch-up vs incumbents. Operational capability is catch-up execution, not durable moat. |
| Network Effects | **1** | → | Solitary-use IDE; no marketplace or cross-client effects. No ecosystem lock-in or viral adoption mechanics. |

**Replication Risks (Digital Value Chain)**

For a 5–15 person team with GenAI tools or agentic platforms:

| Capability | DIY Risk | Time | What They'd Miss |
|---|---|---|---|
| Autocomplete | Low | 1–2 weeks | Cursor's persistent codebase indexing (unnecessary for autocomplete) |
| Indexing + chat (<1M LOC) | Medium | 4–8 weeks | Production latency (<2s); accuracy at 10M+ LOC; re-indexing automation |
| Agent orchestration (MVP) | Medium | 6–8 weeks | IDE integration depth; indexing infrastructure; multi-agent coordination |
| Enterprise compliance | Low | 6–12 months | Third-party audit; regulatory responsibility transfer |

**CIO Skepticism: "My team could build this in 3 months with Cursor and Claude."**

The DIY path is faster on paper but collides with quality realities. Building codebase indexing at 10M+ lines with sub-2-second latency and 80%+ accuracy is 6–12 months, not 3 months. Your best engineers become full-time infrastructure owners, not product builders. Cursor's job is to unlock your team to ship product.

Opportunity cost: 12 months of 5–10 engineers = $1.5–2M salary plus product work *not* shipped. Cursor is $240–600 per developer annually—a rounding error against this.

Maintenance burden is permanent. Index accuracy degrades as code evolves. You maintain a 0.5-FTE team on re-indexing or accept degradation. Cursor owns this as ongoing product investment. The hidden cost of DIY is the 0.5-FTE you never budget for until accuracy breaks in month 8.

**Part C: Riskiest Assumptions**

1. **Organizational ROI (hiring avoidance, velocity) drives VP Eng budget, not IDE speed.** What must be true: VP Eng perceives 15%+ PR cycle reduction as $10–50K value. Gap analysis flags "ROI proof required by Q4 2026." Cursor team has go-to-market depth, but this is unvalidated market fit. Risk: **HIGH**.

2. **Codebase indexing at 10M+ LOC scales and remains durable vs Copilot/JetBrains.** What must be true: Deep indexing survives 18-month feature parity attack. Value Stack flags Q2 2027 deadline. No published benchmarks at scale. Competitors have matching resources. Risk: **MEDIUM**.

3. **LLM licensing costs remain stable; gross margins stay >65%.** What must be true: Wholesale pricing from OpenAI/Anthropic does not rise 3–5x within 24 months. Cursor has zero leverage. If pricing rises, margins compress to 30–40%; business model breaks. Risk: **HIGH**.

Failure of any one assumption collapses TAM and defensibility within 24–36 months.

**Sources**

- Helmer's 7 Powers: https://7powers.com
- Sean O'Neill, "When Code Gets Cheap, What Comes After SaaS?": https://www.linkedin.com/pulse/when-code-gets-cheap-what-comes-after-saas-sean-o-neill-kfsve/ (moat defensibility under commoditization)
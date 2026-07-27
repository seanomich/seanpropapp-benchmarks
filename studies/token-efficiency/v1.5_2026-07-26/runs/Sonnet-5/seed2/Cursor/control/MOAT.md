**Hamilton Helmer's 7 Powers framework** identifies seven distinct sources of durable competitive advantage (Scale Economics, Network Effects, Counter-Positioning, Switching Costs, Branding, Cornered Resource, and Process Power) that allow a business to sustain above-benchmark returns over time (see [7 Powers](https://7powers.com/)).

**Overall defensibility read:** Zero of Cursor's seven Powers currently score at 3 or above. The strongest signals, Branding (developer mindshare) and Switching Costs (codebase-embedding data), are real but early and structurally shallow per the Gap Analysis and Competitive Landscape modules. This is consistent with the Competitive Landscape's own conclusion: Cursor today is "intermediation without a moat." Above-normal returns are not currently supported by structural advantage; they depend on execution converting one of these weak signals into a genuine Power within 24 months.

| Power | Score (1-5) | Trend | Assessment |
|---|---|---|---|
| Branding | **2** | ↑ | Strong developer word-of-mouth ("sharpest tool," per Indie persona JTBD) drives PLG, an early Activity/brand signal. No enterprise trust premium yet; CTO persona still needs board-defensible proof, not brand alone (per Customer Quotes). |
| Network Effects | **2** | → | Cross-session codebase indexing improves fast-apply quality per user, a weak Proprietary Data Moat, but it is single-tenant, not cross-client. No marketplace or community effect compounding value across customers. |
| Switching Costs | **2** | ↓ | Codebase-embedding data creates a real Activity Moat, but Gap Analysis confirms implementation-complexity switching costs erode as AI makes rearchitecture cheaper (Code Cost Curve). Data-rooted lock-in is thin versus reputation-score analogues. |
| Scale Economics | **1** | → | No cost-per-unit advantage that widens with volume; inference is usage-based and largely passed through. Engineering scale economies are compressing industry-wide as AI cuts dev cost, per Value Stack Part B. |
| Counter-Positioning | **1** | ↓ | Microsoft, Anthropic, and OpenAI can all add multi-model routing without cannibalizing anything; there is no revenue Microsoft must sacrifice to match Cursor. Copilot's agentic depth is closing this gap (Competitive Landscape). |
| Cornered Resource | **1** | ↓ | Foundation models, the actual scarce resource in this chain, are owned by Cursor's suppliers, not Cursor (Value Stack Part A). Structurally, Cursor cannot corner the input it depends on most. |
| Process Power | **1** | ↑ | The Accountability/Complexity Moat (SOC 2-mapped attribution, CI/CD-trusted automation) does not exist today per JTBD and Gap Analysis; it is the explicit 12-24 month build target, aspirational, not yet earned. |

**Part B: DIY and Agentic Replication Risks (Digital value chain)**

| Capability | DIY Risk (Team+AI / Agents Only) | Time & Quality vs. Cursor | What They'd Miss |
|---|---|---|---|
| Interactive multi-file editing | High / High | 6-12 months to "good enough" (Competitive Landscape) | Fast-apply latency tuning, polish |
| Background agent automation | Medium / High (native to Claude Code, Codex CLI) | Agents-only path is near-immediate; no build required | Cross-model comparison in one surface |
| CLI/terminal automation | Low / High | First-party tools already ship this | Unified log with interactive sessions |
| Multi-model routing/governance | Low / Low | 12-18 months even for a well-resourced team | Procurement-grade audit trail (unbuilt at Cursor too) |
| Attribution/audit trail | Low / Low | 18-24 months; requires legal/compliance, not just engineering | Nobody has this yet, including Cursor |

A CIO who says "my team could build this in three months" is right about the editor and wrong about the platform. Three months buys a Claude/GPT wrapper with autocomplete and basic multi-file edits, the commoditized layer every competitor already replicates. It does not buy fast-apply latency tuning, multi-model cost arbitrage across labs, or a governed record of which model wrote which line, capabilities that took Cursor years and remain unfinished even at Cursor.

The honest counter is not "you can't build this," it's "you'll spend 18-24 months and specialized legal/compliance effort rebuilding infrastructure neither of us has finished yet." If that CIO's team instead adopts Claude Code or Codex CLI directly (agents-only path), replication risk is not a build question at all, it's a switching decision available today, which is the more dangerous threat than internal DIY.

**Part C: Riskiest Assumptions**

1. **Enterprises will pay a premium for model-agnostic governance over free Copilot.** Must hold: procurement values attribution enough to override near-zero bundled cost. Unvalidated (Discovery & Validation Plan); no committee has said yes with a dollar figure attached.

2. **Cursor can out-build its own suppliers on audit/attribution before they close the gap natively.** Must hold: Anthropic and OpenAI prioritize model quality over enterprise trust infrastructure for 18-24 months. Both labs have compliance teams and enterprise sales motions already; this is not a safe assumption.

3. **Branding and codebase-embedding switching costs compound into durable lock-in rather than eroding.** Must hold: the Code Cost Curve does not commoditize codebase-context advantages the way it has commoditized autocomplete.

Cursor's team has shown strong product and GTM execution (fast PLG scaling, credible funding). But all three assumptions require winning an infrastructure and trust fight against better-capitalized suppliers who did not choose this fight but can enter it cheaply. Credibility on product execution does not transfer automatically to credibility on enterprise compliance infrastructure, an unproven muscle for this team.

**Sources**
- Helmer's 7 Powers: https://7powers.com
- When Code Gets Cheap, What Comes After SaaS?: https://www.linkedin.com/pulse/when-code-gets-cheap-what-comes-after-saas-sean-o-neill-kfsve/ - Code Cost Curve applied to Switching Costs and Scale Economics trend calls.
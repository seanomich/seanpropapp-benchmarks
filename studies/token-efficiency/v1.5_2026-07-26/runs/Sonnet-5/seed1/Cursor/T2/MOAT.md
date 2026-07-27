Hamilton Helmer's 7 Powers framework identifies seven distinct sources of durable competitive advantage, moats structural enough to sustain above-normal returns over time, distinguishing genuine strategic power from temporary competitive strength (see [7 Powers](https://7powers.com/)).

**PART A: 7 Powers Assessment**

Zero of the seven Powers currently score at 3 or above. The strongest candidates (Switching Costs, Branding, Network Effects, Scale Economics) each show early, non-structural indicators rather than durable advantage: workflow embedding exists but is not data-locked, developer enthusiasm is real but does not extend to the enterprise buyer, and usage telemetry is growing but unproven as a reliability differentiator competitors cannot replicate. This is a structurally undefensible position today; the Gap Analysis and Value Stack modules both point to a plausible 12-18 month path toward a real Power (cost-governance lock-in), but that path is unbuilt.

| Power | Score (1-5) | Trend | Assessment |
|---|---|---|---|
| Switching Costs | **2** | → | IDE-fork familiarity and workflow habit create mild friction, but Gap Analysis confirms no data-based lock-in (no admin console, no cost history) yet exists; 2025 pricing backlash showed users willing to consider Cline/Continue, evidencing low actual switching cost. |
| Branding | **2** | → | Genuine developer-community trust in the editor experience, but JTBD/ICP modules show this does not extend to "bet compliance on it" territory; InfoSec treats Cursor as unproven pending SOC 2 and disclosure, capping brand power at the enterprise tier. |
| Network Effects | **2** | ↑ | Cross-codebase telemetry across a large developer base could improve agent reliability over time, a weak data-network effect, but Copilot's larger installed base (per Competitive Landscape) has comparable or greater telemetry scale, so this is not yet Cursor-specific advantage. |
| Scale Economics | **2** | → | Self-serve GTM has low marginal cost, but per-unit cost is dominated by pass-through model-token spend (Value Stack), which does not fall with scale the way engineering-driven SaaS economics once did; the 2025 credit-pricing backlash confirms margin sensitivity, not scale leverage. |
| Process Power | **1** | ↑ | Gap Analysis found no cost-attribution dashboard, no audit trails, no SOC 2 today; MSP roadmap targets these within 12-18 months, so trend is upward, but the power itself does not exist yet and remains vendor-execution-dependent. |
| Counter-Positioning | **1** | ↓ | No business model incompatible with incumbent adoption: GitHub Copilot is actively closing the agentic-reliability gap without cannibalizing Microsoft's bundled model (Competitive Landscape), so Cursor's current approach is matchable, not structurally blocked for competitors. |
| Cornered Resource | **1** | ↓ | Cursor holds no exclusive data, license, or partnership; it depends on OpenAI, Anthropic, and Google APIs, each simultaneously a supplier and a direct competitor (Initial Framing, Competitive Landscape), the opposite of a cornered resource. |

**PART B: Replication Risks, Digital Value Chain (DIY and Agentic)**

| Capability | DIY Risk (Team+AI / Agents Only) | Time & Quality vs. Cursor | What They'd Miss |
|---|---|---|---|
| Autocomplete/inline edit (Tab, Cmd+K) | High / High | Weeks; near-parity achievable | Polish and cross-file context tuning, but this layer is already commoditizing industry-wide |
| Multi-file agent execution (Composer/Agent mode) | Medium / Low-Medium | 6-18 months; lower reliability | Telemetry-tuned reliability built from usage across thousands of external codebases |
| Cost-attribution and compliance layer | Low / Low | 12-36 months; gated by audit cycles | SOC 2 Type II and cross-provider audit trails require external certification Cursor itself has not completed |
| Cross-org reliability tuning | Low / Low | Not realistically buildable in-house | Cursor's installed-base data advantage, its only plausible emerging moat |

Your team could plausibly reproduce Cursor's autocomplete and inline-edit layer in three months; that layer is already being commoditized by every foundation lab and by free tools like Cline and Continue, so you would only be replicating what is becoming free anyway. What you would not replicate is reliability on genuinely complex, multi-file changes, tuned from telemetry across a developer base far larger than yours, and that gap is 6-18 months even with strong internal talent.

But the honest answer is: don't buy Cursor for the coding layer alone, because Cursor itself doesn't yet have a durable moat there either. Buy it, if at all, for the governance layer, per-team cost attribution, model-dependency disclosure, compliance evidence, that Cursor has committed to shipping within 12-18 months (Gap Analysis) and that neither your team nor most agentic tools will prioritize building internally.

Today, that governance layer does not exist. A skeptical CIO is right to withhold budget until it ships; the pitch is conditional on execution, not a case for paying now.

**PART C: Riskiest Assumptions**

1. **The governance layer converts shadow-IT into governed contracts before Copilot closes the reliability gap.** Must be true: Cursor ships cost dashboard and disclosure within 12-18 months (Gap Analysis timeline) and CTOs value this over price/features (untested per Discovery Plan). Credibility: PLG execution is proven; enterprise-compliance execution is unproven for this team.
2. **Multi-model dependency remains a strength, not a liability.** Must be true: OpenAI, Anthropic, and Google keep API access open and don't launch superior bundled editors. Credibility: reasonable near-term, but concentration risk with competing suppliers is structurally uncomfortable long-term.
3. **Telemetry compounds into a durable reliability moat.** Must be true: cross-codebase tuning stays ahead of labs improving native agentic capability. Credibility: unproven; Copilot's larger base is a real counter-argument.

**Sources**
- [7 Powers](https://7powers.com) - framework applied throughout Part A.
- Prior modules (Value Stack, Gap Analysis, Competitive Landscape, JTBD) - used for evidence citations; no new external research this module.
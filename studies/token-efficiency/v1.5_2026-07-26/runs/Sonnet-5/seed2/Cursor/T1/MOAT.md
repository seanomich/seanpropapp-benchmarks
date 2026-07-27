The Hamilton Helmer 7 Powers framework identifies seven sources of durable competitive advantage, benefits that are both non-replicable and significant enough to drive persistent differential returns, and is used here to test whether Cursor can sustain above-normal margins as AI compresses the cost of writing code (see [7 Powers](https://7powers.com/)).

**Overall defensibility read:** Zero of Cursor's seven Powers currently score at 3 or above. The strongest candidates, Switching Costs, Branding, and Scale Economics, all sit at 2: real but immature, and each is either eroding (Switching Costs, as the Code Cost Curve makes rearchitecture cheaper) or capped by an unbuilt governance layer (Branding, per the JTBD digest's finding that 3 of 5 personas need trust Cursor hasn't earned). This is a company with UX leadership but no structural moat today; the entire investment case rests on whether Process Power (governance/audit) can be built into a real Power within the 12-24 month window before Microsoft and the model labs close it.

| Power | Score (1-5) | Trend | Assessment |
|---|---|---|---|
| Switching Costs | **2** | ↓ | Activity Moat: rules files, keybindings, team workflow habits create real but shallow friction. No Proprietary Data Moat (no cross-codebase retained context). Value Stack digest: Code Cost Curve halves rearchitecture cost ~yearly, eroding this further. |
| Branding | **2** | → | Genuine developer mindshare/word-of-mouth trust (Customer Quotes: strong evidenced benefit among engineers). But JTBD digest shows this doesn't transfer to the enterprise buying office, which needs a compliance trust premium Cursor hasn't earned (no SOC 2, no audit trail). |
| Scale Economics | **2** | → | PLG motion lowers CAC as install base grows (Market Sizing digest), a GTM scale benefit. No cost-to-serve advantage: model inference costs are usage-based pass-throughs (Competitive Landscape: "margin exposed to model pricing"), so unit economics don't improve structurally with scale. |
| Process Power | **1** | ↑ | Absent today; Gap Analysis flags SSO/audit as "Critical/Build," unbuilt, zero paying reference customers. Trend up only if MSP (basic SSO + audit log) ships in the 9-12 month window the Discovery Plan targets; currently a roadmap bet, not an asset. |
| Counter-Positioning | **1** | → | Model-agnostic routing doesn't force Microsoft to cannibalize anything; GitHub Copilot could add multi-model support without giving up Copilot revenue. This is a feature choice, not an incumbent's dilemma. Positioning module correctly frames this as a claim, not yet a Power. |
| Cornered Resource | **1** | ↓ | Zero proprietary model or dataset. Fully dependent on Anthropic/OpenAI APIs (Initial Framing: "crux" tension), and those same labs now ship competing first-party CLI agents (Claude Code, Codex CLI), converting a supplier relationship into a disintermediation threat. |
| Network Effects | **1** | → | No cross-client data effects, no marketplace, no community-generated asset that compounds with users. Each seat's usage doesn't make the product better for other customers. Nothing in prior modules evidences this dimension existing in any form. |

**Part B: DIY and Agentic Replication Risk (Digital value chain)**

| Capability | DIY Risk (Team+AI / Agents Only) | Time & Quality vs. Cursor | What They'd Miss |
|---|---|---|---|
| Autocomplete/chat | High / High | Days; near-parity (Cline, Aider already match free) | Nothing material; already commoditized |
| Multi-file agentic editing | Medium / Medium | 3+ months to approximate, 12-24 months to match reliability | Apply-edit reliability, context/retrieval accuracy tuned over time |
| Governance/audit/SSO | Low / Low | Neither Cursor nor DIY teams have this today | N/A, this is the contested capability, not yet anyone's moat |
| Model-agnostic routing | Medium / High (agent labs building this natively) | 6-12 months for a team; labs may ship faster | Cross-model failover UX, but low switching cost to replicate |

A skeptical CIO saying "my team could build this in three months" is right about the autocomplete and basic chat layer, that ground is already free and commoditized, per Cline and Aider. They are wrong about the full agentic editing experience: matching Cursor's apply-edit reliability and multi-file context accuracy at production quality is a 12-24 month tuning problem, not a sprint, and most 5-15 person teams will underestimate the retrieval-accuracy tail.

The more honest answer, though, is that Cursor doesn't yet have the thing worth paying an annual subscription for. Today's core value (agentic UX) is real but replicable within two years and already partially free elsewhere. The pitch should not be "you can't build this," it should be "you're not paying for what exists, you're pre-paying for the governed, model-agnostic control plane we're building, and reference the delivery timeline honestly."

Sell the option, not the asset: if governance ships on schedule (9-12 months per Gap Analysis), switching away becomes costly precisely because audit and access data accumulates. If it doesn't ship, you've paid a UX premium for something OSS tools approximate within a year, and you should renegotiate down accordingly.

**Part C: Riskiest Assumptions**

1. **Enterprises will pay a premium for model-agnostic governance rather than accept Microsoft/Copilot bundling.** Must be true: security/audit becomes a distinct budget line, not folded into existing Microsoft agreements. Credibility: unproven, zero governance reference customers (Future Press Release, Gap Analysis); Anysphere is a 4-year-old, UX-first team with no demonstrated compliance/process-power track record.
2. **Cursor ships MSP governance (SSO+audit) in 9-12 months without diverting the Composer roadmap.** Must be true: engineering capacity scales in parallel across two product surfaces. Credibility: plausible given PLG-funded growth, but Discovery Plan itself flags this as unvalidated and success-gated on a ±20% estimate.
3. **The model labs' first-party CLIs don't capture the Agentic Tool Builder persona and enterprise governance budget before Cursor's window closes.** Must be true: Anthropic/OpenAI prioritize model sales over vertically integrating distribution. Credibility: weak; both labs are already shipping direct competitors (Claude Code, Codex CLI), the opposite incentive.

No power today clears the bar for durable above-normal returns; the thesis is a time-boxed bet that Process Power can be built before dependency risk (Cornered Resource, trending ↓) closes the window.

**Sources**
- Helmer's 7 Powers framework: https://7powers.com
- "When Code Gets Cheap, What Comes After SaaS?" (Sean O'Neill): https://www.linkedin.com/pulse/when-code-gets-cheap-what-comes-after-saas-sean-o-neill-kfsve/ - Code Cost Curve/moat erosion framing applied to Switching Costs and Cornered Resource trends.
- "Build vs Buy" (Sean O'Neill): https://www.linkedin.com/pulse/build-vs-buy-make-beer-taste-better-sean-o-neill/ - CIO pitch build-cost framing.
- Prior session digests (Competitive Landscape, Value Stack, JTBD, Gap Analysis, Discovery & Validation Plan) - carried-forward evidence base, no new external research this module.
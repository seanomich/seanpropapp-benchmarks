Hamilton Helmer's 7 Powers framework identifies seven structural sources of durable competitive advantage (Scale Economics, Network Effects, Counter-Positioning, Switching Costs, Branding, Cornered Resource, Process Power) that let a business sustain above-normal returns over time (see [7 Powers](https://7powers.com/)).

**Overall defensibility read:** Cursor currently holds one Power at 3 or above: Switching Costs, driven by team-level workflow habituation (Eng Manager standardization motion, IC daily-use embedding documented in prior modules). Every other Power scores 1-2, meaning Cursor's edge rests on a single, erodable source of advantage, not a durable structural moat. One Power at 3 can sustain above-normal returns if it deepens, but the trend points down: the Code Cost Curve (O'Neill) is compressing that switching-cost advantage faster than Cursor is building the governance and API layers needed to replace it.

| Power | Score (1-5) | Trend | Assessment |
|---|---|---|---|
| Switching Costs | **3** | ↓ | Bottoms-up rollout creates real team habituation (custom rules, Eng Manager standardization per JTBD module). But Value Stack module confirms no proprietary data lock-in vs. GitHub; Code Cost Curve makes re-implementing workflows cheaper each year, eroding this over time. |
| Branding | **2** | → | Strong developer mindshare/trust among ICs (proven PMF, best-in-class UX per Competitive Landscape). No enterprise "bet my compliance on this vendor" trust; SSO/audit immaturity (Gap Analysis) blocks translating IC love into an economic-buyer brand premium. |
| Scale Economics | **2** | ↓ | Bottoms-up motion gives modest CAC efficiency, but engineering-scale economies are structurally eroding as AI compresses build cost (Value Stack). Anthropic, OpenAI, and Microsoft all outscale Cursor in compute, data, and distribution. |
| Cornered Resource | **2** | → | In-house fast-edit model is a real technical asset but not an exclusive input; no proprietary dataset, license, or scarce talent pool competitors structurally cannot access. Model-provider CLIs (Claude Code, Codex) approximate this without Cursor's stack. |
| Network Effects | **1** | → | No confirmed cross-client data flywheel; usage does not verifiably make the product better for other customers. Value Stack module found no proprietary data asset accumulating across the customer base. |
| Counter-Positioning | **1** | ↓ | Cursor has no business model incumbents can't copy without cannibalizing revenue. The reverse is true: Microsoft's free Copilot bundling is counter-positioning against Cursor, and that advantage is strengthening, not weakening. |
| Process Power | **1** | ↑ | SSO, audit trails, admin policy, SOC2 status are all open/unresolved per Gap Analysis ("Critical/Build," non-negotiable for v1). Trend is up only because leadership has committed to building it, not because it exists today. |

**Part B: DIY and agentic replication risk (12-24 month horizon)**

| Capability | DIY Risk (Team+AI / Agents Only) | Time & Quality vs. Cursor | What They'd Miss |
|---|---|---|---|
| Agentic multi-file editing | Medium / High | 3-6 months to functional parity via Aider/Cline + Claude API; UX polish lags 12-24 months | Fast-edit model latency, context-management refinement |
| SSO / audit / admin controls | Low / Low | Weeks to wire SSO via Okta; audit UX harder to match natively | Integrated compliance UX, certifications |
| Priced agentic API/CLI | Low / N/A | Agentic-only prospects already default straight to Claude Code or Codex CLI | Nothing; this is Cursor's real exposure point |
| IDE-native context/workflow | Medium / Medium | 6-12 months via VS Code extension + API calls; edit-model quality gap persists | Proprietary low-latency model, years of UX iteration |

Your team could stand up an agentic coding harness with Claude or GPT in three months, that part is true, and pretending otherwise would undercut this pitch's credibility. What that harness will not include on day one is the fast, low-latency edit model tuned specifically for multi-file diffs, the accumulated UX refinement from Cursor's install base, or the SSO, audit, and admin controls your own compliance team will eventually demand. Building the demo is cheap; building and maintaining the last 20% (context handling at scale, edit-model tuning, governance) is where internal projects historically stall.

The honest counter-argument is that this gap is closing, not fixed. Open-source harnesses (Aider, Cline, Continue.dev) wired to the same frontier models are improving quickly, and Anthropic and OpenAI ship their own CLIs that bypass Cursor entirely for engineers who don't need a GUI. If your team is agentic-workflow-heavy rather than IDE-loyal, the DIY-via-CLI path is genuinely competitive today, not in three years.

The subscription buys you the parts that are hardest to DIY well: a maintained, fast-edit model, an IDE experience your engineers already prefer over raw chat copy-paste, and (once shipped) enterprise governance you would otherwise have to build and own the liability for. Pay for it as a hedge against your own team's opportunity cost, not because it's technically unbuildable.

**Part C: Riskiest assumptions**

1. **Enterprise/Business-tier willingness-to-pay holds at scale.** Must be true: pricing survives Copilot's free bundling and 20%+ sustained cycle-time gains hold beyond pilots. Only individual-tier WTP is evidence-backed (Discovery module); enterprise is vendor-reported, unvalidated. Credibility: unproven, this is the single largest gap between pitch and evidence.

2. **SSO/audit/admin ships and closes the DevEx gatekeeper objection before Microsoft/Anthropic harden their advantage.** Must be true: Cursor executes a compliance build-out (a different muscle than product velocity) within 18-24 months. Credibility: moderate; Anysphere has shown strong product execution speed but no demonstrated enterprise-compliance GTM track record in prior modules.

3. **UX/switching-cost moat compounds faster than model providers commoditize the IDE layer.** Must be true: Cursor converts usage into durable data/workflow lock-in before Claude Code or Codex ship comparable GUIs. Credibility: low-moderate; Anthropic is simultaneously Cursor's supplier and its most credible disintermediation threat, a structural conflict Cursor cannot fully engineer around.

**Sources**
- [7 Powers](https://7powers.com) - framework and scoring calibration
- When Code Gets Cheap, What Comes After SaaS?: https://www.linkedin.com/pulse/when-code-gets-cheap-what-comes-after-saas-sean-o-neill-kfsve/ - Code Cost Curve applied to Switching Costs trend
- You Don't Need More Engineers: https://www.linkedin.com/pulse/you-dont-need-more-engineers-better-strategic-bets-sean-o-neill-s0vze/ - CIO pitch framing
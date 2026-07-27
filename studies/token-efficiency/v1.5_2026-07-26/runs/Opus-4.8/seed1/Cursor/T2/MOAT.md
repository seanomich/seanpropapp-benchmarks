Hamilton Helmer's 7 Powers is a strategic model identifying the seven sources of durable competitive advantage that let a business sustain above-normal returns over time (see [7 Powers](https://7powers.com/)).

**PART A - Helmer's 7 Powers Assessment**

**Overall defensibility read:** Cursor has two Powers at 3 or above: Branding (developer mindshare makes "Cursor" the default AI-IDE reference, driving near-zero-CAC viral adoption) and Counter-Positioning (model-neutrality is a stance the frontier-model providers structurally cannot copy without cannibalizing their own first-party lock-in, and Microsoft cannot copy without un-bundling Copilot). Both are real but erodible: the brand sits on a replicable VS Code fork, and counter-positioning only holds while no single model wins decisively. Every durable Power (Switching Costs, data-rooted Network Effects) is still aspirational, gated on enterprise governance and code-context memory Cursor has not yet shipped.

| Power | Score (1-5) | Trend | Assessment |
|---|---|---|---|
| Branding | **3** | → | "Cursor" is the category-defining AI-IDE name (Initial Framing: est $1M to est $500M-$1B in ~2 years on viral pull). But this is mindshare, not a compliance trust premium; Security/Procurement still gate enterprise (ICP). Erodes as Copilot and first-party CLIs close the UX gap. |
| Counter-Positioning | **3** | → | Model-neutrality (Positioning: "no frontier supplier gets a read on your code") is a position Anthropic/OpenAI/Google won't adopt without cannibalizing first-party lock-in, and Microsoft won't without un-bundling Copilot. Holds only while no model wins decisively. |
| Switching Costs | **2** | ↑ | Today switching is one download, near-zero lock-in (JTBD: Staff Engineer). Durable only if Cursor ships admin/SSO/SCIM, audit, and cross-repo code-context memory (Gap Analysis MSP). Data-rooted lock-in would be sticky; implementation lock-in erodes as AI cheapens rearchitecture. |
| Scale Economics | **2** | ↓ | No structural cost moat: Cursor pays variable inference to supplier-competitors who own pricing (Value Stack). GTM virality is a distribution advantage, not a unit-cost one. Engineering scale economies compress as code-production cost halves ~yearly. |
| Process Power | **2** | ↑ | Genuine product-velocity and context-quality execution lead (Competitive Landscape). But this is a moving target, not an embedded asset; the compliance/audit/customer-success operations that would make it a Power are still being built. |
| Network Effects | **2** | ↑ | Weak today: no cross-client data effect, community is mindshare not lock-in. Proprietary cross-repo benchmarks/memory could create a data network effect, but that asset does not yet exist (Gap Analysis defers it to v3). |
| Cornered Resource | **1** | → | None. Cursor controls no proprietary dataset, no exclusive model access, no regulatory license; it rents the costliest input (frontier models) from its own emerging rivals (Value Stack). |

**PART B - Replication Risks (DIY and Agentic, Digital value chain)**

| Capability | DIY Risk (Team+AI / Agents Only) | Time & Quality vs. Cursor | What They'd Miss |
|---|---|---|---|
| AI editor + autocomplete | High / Med | 1-3 mo; quality near-parity (it is a VS Code fork on the same models) | Nothing durable; this is the erodible layer |
| Multi-model routing | High / Med | 1-2 mo; parity | Polish, but commoditizing as providers standardize |
| Enterprise governance (SSO, no-train, audit) | Low / Low | 9-18 mo; below parity | Contractual no-train, SOC 2, billing/usage caps |
| Cross-repo code-context memory | Low / Low | 18-36 mo; far below parity | Accumulated proprietary context; the only real moat |

**Pitch to a skeptical CIO ("My team could build this in 3 months with Cursor and Claude"):** You are right, and that is exactly the point: the editor is a commodity you should not waste headcount rebuilding. What your three engineers cannot build in three months is the governed control layer underneath it: contractual no-train agreements with every model provider, audit logs of every prompt and code fragment that leaves your perimeter, SSO/SCIM, and per-task spend caps that keep your inference bill predictable. That is compliance and vendor-management infrastructure, not code, and it is what your own Security team will demand before they approve any of this at scale.

Building it yourself also means you, not us, carry the accountability: when a frontier model changes pricing or retires an endpoint, your internal tool breaks and your team owns the fire. We absorb that volatility across thousands of customers and stay model-neutral, so you are never locked to the single supplier who is also selling you the model and reading your roadmap.

The honest part: if all you need is autocomplete for a five-person team, do build it. Our value compounds only as you scale to hundreds of engineers and the governance, neutrality, and cross-repo context become the system-of-record. Below that threshold, we are not worth the subscription, and I would rather you knew that now.

**PART C - Riskiest Assumptions for Cursor Proposition**

1. **Developer love converts to governed, top-down enterprise contracts before suppliers close the UX gap.** Must be true: Security/Procurement approve third-party model egress at scale, and enterprise revenue mix is material, not prosumer-dominated. The single unvalidated datapoint (enterprise mix and NRR by segment, flagged in every prior module) decides the entire est $29B thesis.

2. **Cursor builds durable switching costs (code-context memory, governance) faster than model providers commoditize the editor from below.** Must be true: the v1 governance bundle ships inside 12-18 months (Value Stack deadline) and proprietary cross-repo context accumulates into a data moat before margins compress.

3. **Agent-task spend routes through Cursor's runtime, not first-party CLIs (Claude Code, Codex, Gemini).** Must be true: Cursor's CLI/agent surface reaches parity with tools built by the firms that own the model. This is the gravest risk and the least secured (XL effort, Gap Analysis).

**Credibility:** The team has demonstrated exceptional execution velocity and product taste (est $1M to est $500M-$1B run-rate, est $29B valuation) and is well-funded. That earns the wedge. It does not prove they can build enterprise governance operations and out-execute their own suppliers on the agent runtime, two capabilities adjacent to but distinct from the editor craft that got them here. Verdict: a strong team with a real brand and one genuine counter-position, but a structurally undefensible cost base until Powers 4 and 2 convert from aspiration to asset. Bold vision; defensibility unproven.

**Sources**
- [7 Powers](https://7powers.com/) - Helmer framework for scoring durable advantage.
- [When Code Gets Cheap, What Comes After SaaS? (Sean O'Neill)](https://www.linkedin.com/pulse/when-code-gets-cheap-what-comes-after-saas-sean-o-neill-kfsve/) - Code Cost Curve, moat erosion, seat-to-agent-task migration.
- [Build vs Buy (Sean O'Neill)](https://www.linkedin.com/pulse/build-vs-buy-make-beer-taste-better-sean-o-neill/) - DIY threat framing for the CIO pitch.
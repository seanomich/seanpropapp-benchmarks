Cursor's core value driver is engineer-hours reclaimed, not lines of code generated. The verified beachhead (per Competitive Landscape and JTBD digests) is IC flow-state preservation during multi-file agentic edits: turning multi-day refactors into single-session work. Vendor-reported "multiples of velocity" claims remain unvalidated (Discovery & Validation Plan flags 30-50% downward discount on stated WTP). The more defensible value-creation story for an investor is cost-per-feature-shipped: if a $150-200K/yr engineer reclaims even 15-20% of cycle time, that's est $25-40K/yr in avoided incremental headcount per seat, an order of magnitude above the $240-480/yr Pro/Business price. This gap is why pricing power currently exceeds cost to serve, but it also means the value capture is nowhere near the ceiling of value creation, room competitors can exploit on price.

**Cost to Serve (indicative, based on public information):** the dominant cost is inference: tokens routed to Anthropic/OpenAI for agentic multi-file edits plus Cursor's in-house fast-edit model for Tab completions. Agentic workloads (multi-file reasoning, longer context windows) are materially more token-intensive than autocomplete, plausibly 5-15x the inference cost of a single-line suggestion. Secondary costs: enterprise support/onboarding (currently thin per Gap Analysis, itself a flagged build gap), SOC2/compliance overhead, and near-zero marginal infra beyond model API spend since Cursor doesn't run its own frontier models. Assumptions requiring validation on re-run: actual blended token cost per active seat per month, whether Cursor holds negotiated volume discounts with Anthropic/OpenAI, and support cost per enterprise account. A swing in per-token pricing from foundation-model providers (a real risk given Cursor's dual supplier/competitor relationship with Anthropic) directly compresses gross margin; this is the single most consequential unknown in this analysis.

**Pricing Mechanic Design:** move from pure seat pricing toward a hybrid: base seat fee (covers Tab/autocomplete, low marginal cost) plus metered agentic usage tied to a value-correlated unit, such as accepted-edit volume or agentic task completions, not raw tokens (which customers can't predict or reason about). This keeps predictability (flat base fee) while aligning revenue with the actual value driver (agentic edits, the scarce/differentiated capability per Value Stack digest) rather than seat count, which is easy for a competitor or a customer's own OSS harness (Aider, Cline, Continue.dev) to undercut. Defensibility against DIY: base fee should be priced below the assembly cost of stitching together an open-source harness plus direct API calls once SSO/audit/admin controls are counted as a bundled cost avoidance, this is the enterprise trust layer's commercial justification, not just a compliance checkbox.

**Pricing Comparison:** Cursor Business (est $40/seat/mo + overages) sits above GitHub Copilot Business/Enterprise ($19-39/seat/mo, Microsoft-bundled) and above Claude Code's usage-based model (no seat floor, can spike unpredictably at scale). This is a premium position, justified only while the UX/enterprise-trust gap holds (per Moat Deep Dive, Switching Costs is the one Power scoring above 2, and it's declining). Against OSS harnesses wired to raw model APIs, near-zero marginal cost, Cursor's entire premium rests on UX and governance, not on doing something DIY can't eventually replicate (Competitive Landscape: agentic editing parity via Aider/Cline rated Medium-High risk, 3-6 months).

**Scenario Analysis (Year 1 ARR, Business/Enterprise tier, illustrative):**

| Scenario | ACV assumption | 10 customers | 25 customers | 50 customers |
|---|---|---|---|---|
| Conservative | est $30K (seat-heavy, price pressure from Copilot bundling) | $300K | $750K | $1.5M |
| Base case | est $75K (hybrid seat+metered, moderate agentic adoption) | $750K | $1.875M | $3.75M |
| Optimistic | est $150K (metered agentic usage scales with team size/adoption) | $1.5M | $3.75M | $7.5M |

These are planning-level estimates, not validated deal data; actual enterprise ACV depends on org size within the 50-2,000-dev ICP band and unverified per Elevator Pitches/Future Press Release digests.

**Migration Path:** grandfather existing Pro/Business seat-holders at current pricing through their next renewal cycle to avoid a revenue cliff or churn spike; introduce the metered agentic tier as an opt-in add-on for new agentic-workflow features (the priced API/CLI flagged as Critical/Build in Gap Analysis) rather than a forced repricing. New enterprise logos default to the hybrid model from day one. This sequencing avoids re-litigating price with the self-serve/IC base (Cursor's proven PMF segment) while testing the metered model's willingness-to-pay signal on net-new enterprise deals first.

**Questions to Improve This Analysis:**
1. What is Cursor's actual blended inference cost per active seat per month, and does it have negotiated volume pricing with Anthropic/OpenAI?
2. What is current gross margin by tier (Pro vs. Business vs. Enterprise)?
3. What is net revenue retention and expansion rate on existing Business/Enterprise accounts?
4. Has Cursor tested any metered/usage-based pricing publicly, and what was the WTP signal (behavioral, not stated)?
5. What percentage of enterprise deals stall or are lost specifically on SSO/audit/governance gaps versus price?
6. What is the actual cost of an enterprise support/onboarding motion today (headcount, tooling)?
7. At what price point does churn to OSS harnesses (Aider, Cline, Continue.dev) measurably increase, if observable in usage data?

**Sources**
- [Cursor pricing](https://cursor.com/pricing) - reference point for Pro/Business tier structure (prior module context)
- O'Neill, "When Code Gets Cheap, What Comes After SaaS?" - Code Cost Curve framing applied to inference cost and DIY threat
- O'Neill, "You Don't Need More Engineers" - value creation framing around headcount avoidance
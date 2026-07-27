**Part A**

The Value Stack maps where value is created and captured across the layers serving Cursor's mid-market and enterprise engineering ICP, from the foundation model underneath to the engineering org that ultimately pays.

| Value Stack Layer | Cursor's Role | Current Value Capture | 24-Month Outlook |
|---|---|---|---|
| End Customer (engineering org) | Payer/beneficiary | Pays est $20-40/seat/mo or $200K-$2M+ enterprise ACV (Market Sizing); receives faster PR cycles, less boilerplate labor | Winner: gets more output per dollar as the curve compresses |
| Foundation Models (OpenAI, Anthropic, Google) | Cursor's supplier, direct COGS | Captures a share of every Cursor subscription and usage charge; exact split unverified | Winner/Holds: model quality remains the scarce input; providers can absorb the IDE layer if they choose (12-24mo risk, per Competitive Landscape) |
| Cloud Infrastructure (AWS, Azure, GCP) | Hosts Cursor and inference | Usage-based infra fees, scales with volume | Holds: essential, low differentiation, but demand-driven revenue grows |
| System of Record (GitHub/GitLab, Microsoft) | Owns repo, identity, CI/CD, and the Copilot bundle | Captures via GitHub Enterprise/M365 EA attach; near-zero marginal cost distribution | Winner: bundling power is the single biggest structural threat identified across prior modules |
| Focused Applications (Cursor, Windsurf, Replit, Claude Code) | Cursor's own category | Est hundreds of millions in ARR (unverified, per Initial Framing); subscription + usage | Contested: Holds only if a durable context/orchestration moat is built; otherwise drifts toward Loser as capability commoditizes |
| Internal IT / DIY (OSS agents: Continue, Cline, Void + raw APIs) | Substitute threat, not a customer of Cursor | Near-zero dollar capture, but real cost-avoidance value for price-sensitive teams | Winner for cost-sensitive segment (Prosumer, per JTBD), pressure on Cursor's pricing power |
| Systems Integrators / Professional Services | Migration and rollout support | Modest, deal-linked fees | Holds: steady but not a growth layer |

Cursor sits today as a **Focused Application**, not yet a System of Record or a Vertical SaaS with a durable moat. It has strong product-market fit at the individual/team level (Staff Engineer Fit=5, per JTBD) but has not yet built the enterprise trust layer (SOC 2 Type II, data residency, IP indemnification) that would let it capture System of Record-adjacent value. Until that gap closes, GitHub/Microsoft's System of Record position captures disproportionate value through bundling, not superior product.

**Part B**

The Code Cost Curve: the cost to produce equivalent code output has been halving approximately every 12 months, driven by GenAI coding tools ([When Code Gets Cheap: What Comes After SaaS?](https://www.linkedin.com/pulse/when-code-gets-cheap-what-comes-after-saas-sean-o-neill-kfsve/)).

**What gets cheaper:** single-file autocomplete, boilerplate generation, and now, increasingly, multi-file agentic edits, the exact capability Cursor markets as its differentiator today. OSS agents (Continue, Cline, Void) already replicate much of this at near-zero cost, and frontier labs are shipping comparable agent modes directly (Claude Code, Codex CLI). The "agent completes a cross-repo task" capability is on a fast path to commodity.

**What gets more valuable:** proprietary cross-repo context accumulated across a customer's history, enterprise trust infrastructure (SOC 2, audit trails, IP indemnification), and switching costs from deep IDE/workflow integration. None of these are code-cost-sensitive; they compound with deployment tenure and cannot be replicated by a cheaper model call.

**Timeline pressure:** at 12 months, pricing pressure from OSS/DIY agents is already live in the Prosumer segment (per JTBD, WTP is elastic against improving free tools). At 24 months, model providers absorbing IDE functionality natively (flagged repeatedly across prior modules) would strip Cursor's core value proposition if no context moat exists. By 36 months, without a shipped enterprise trust layer, Cursor's current value proposition is materially exposed: the underlying agent capability will be a commodity input available from multiple sources at low marginal cost.

**Part C**

**Winners:** foundation model providers (capture margin regardless of which IDE wins); GitHub/Microsoft (bundling converts commoditized capability into distribution power); enterprises buying engineering output (get more for less).
**Losers:** individual-seat-priced coding tools without a context or trust moat (commodity pricing pressure); and, honestly, the labor pool most directly substituted, junior/boilerplate-focused engineering roles, faces near-term wage and demand pressure as agents absorb that work, even if Jevons Paradox eventually expands total engineering demand.
**Cursor today** sits closer to the Loser side of Focused Applications: strong usage, no proprietary model, thin compliance narrative. To move toward Winner, it must convert accumulated cross-repo context into a durable moat and close the SOC 2/data residency/IP indemnification gap (per Gap Analysis) before Copilot Enterprise's next renewal cycle forecloses the enterprise segment on procurement grounds, not product grounds.

**Part D**

The Jevons Paradox: as technological progress increases the efficiency of resource use, total consumption of that resource tends to increase rather than decrease ([Jevons paradox, Wikipedia](https://en.wikipedia.org/wiki/Jevons_paradox)).

As code gets cheaper, total demand for software output should rise (more features shipped, more internal tools built), but Cursor does not automatically capture that surplus. Cursor sits closer to the commodity-pressure end of the spectrum today: its core "agent writes code" capability is interchangeable with Claude Code, Codex CLI, and OSS agents, and Microsoft can bundle equivalent capability at near-zero marginal cost. Surplus capture would require owning something buyers cannot get cheaper elsewhere: accumulated organizational context, verified enterprise trust, or a metering unit (verified merged output) that ties price to outcome rather than seat count, as floated in the 10x Alternative Positioning. Without one of these, rising demand for AI-assisted coding will flow disproportionately to the bundlers and model providers, not to Cursor.

**Sources**

- [When Code Gets Cheap: What Comes After SaaS?](https://www.linkedin.com/pulse/when-code-gets-cheap-what-comes-after-saas-sean-o-neill-kfsve/) - Code Cost Curve and Value Stack framework applied throughout Parts A and B.
- [Jevons paradox, Wikipedia](https://en.wikipedia.org/wiki/Jevons_paradox) - definition applied in Part D.
**Selected Personas**

Five personas selected from the ICP, applying B2B rules (minimum 2 Buying Office, minimum 2 User):

1. CTO / VP Engineering, Enterprise (Buying Office) - Controls $50K-500K/yr deal sizes; enterprise conversion is load-bearing for the $9B valuation thesis
2. Engineering Manager, SMB (Buying Office) - Highest-volume buyer segment by org count; primary trial-to-paid conversion lever in the PLG funnel
3. Senior / Staff Developer (Key User) - Highest ICP fit (5/5); the entire PLG motion depends on this persona's daily use and internal advocacy
4. Security / Compliance Lead (Buying Office Veto) - Lowest ICP fit (2/5); understanding their unmet JTBD reveals the structural enterprise conversion blocker
5. Platform / Integration Engineer (Agentic / User) - The 12-month API window flagged in the ICP; programmatic access needs are distinct from interactive developer use

**JTBD Analysis**

| Persona | Primary JTBD ("When I... I want to... so I can...") | Emotional/Social JTBD | Current Workaround | Switching Trigger |
|---|---|---|---|---|
| CTO / VP Engineering | When I must ship faster without growing headcount, I want evidence AI tooling delivers measurable velocity, so I can justify spend to the CFO | Anxiety: approving $200K+ that doesn't move the metric; wants to be seen as a CTO who bets right early, not one who chases hype | Copilot enterprise contract (already paying); internal build on OpenAI API; formal vendor pilot with ROI template | Public DORA benchmark data from a comparable company using Cursor; or engineering team demanding switch at Copilot renewal |
| Engineering Manager, SMB | When senior devs are bottlenecked on review and context-switching, I want a tool the whole team adopts without retraining, so I can raise throughput without a new headcount req | Anxiety: another tool only the top 20% of the team actually uses; wants to be the one who found the 10x move, not the hype chaser | Team Copilot trial; ChatGPT in a separate browser tab; senior devs manually unblocking juniors | Three or more developers already on personal Cursor accounts demanding a team switch; visible sprint velocity gap between Cursor and non-Cursor users |
| Senior / Staff Developer | When I tackle cross-cutting refactors across dozens of interdependent files, I want an AI that holds full codebase context, so I can complete in hours not days | Anxiety: context loss mid-task causing a production incident; wants to be the engineer who ships the hardest features cleanest | Copilot for line completion; ChatGPT with manual copy-paste of relevant files; custom extraction scripts | One successful agent-mode completion on a task that would have taken two-plus days: the "aha" moment that converts to a paid account and internal advocacy |
| Security / Compliance Lead | When my company evaluates a third-party AI coding tool, I want proof that code never leaves our control or trains external models, so I can sign off without an audit finding | Anxiety: a breach or SOC 2 failure traced back to a tool they personally approved; wants to enable engineering speed without creating legal exposure | Blocking the tool entirely; approving only on-prem alternatives (Tabnine); watching engineers use personal accounts as a workaround | Certified private VPC or on-prem deployment with audit logs and a signed DPA; without this, no switching trigger exists - this is a product gap, not a messaging problem |
| Platform / Integration Engineer | When I automate code tasks in CI/CD pipelines, I want a Cursor agent API, so I can embed AI coding in internal tooling without a developer sitting at the keyboard | Anxiety: building brittle UI automation that breaks with every Cursor product update; wants to be the engineer who built the AI infrastructure the whole org depends on | OpenAI and Anthropic APIs called directly in Python scripts; Playwright automation against Cursor UI; manual developer-in-the-loop workflows | A documented, versioned headless API or MCP server endpoint; without it, this persona builds on model provider APIs directly, bypassing Cursor entirely |

**Agentic/Integration Note**

The Platform / Integration Engineer is currently excluded from Cursor's reachable TAM in practice. Agent-mode is UI-only; programmatic access requires either brittle UI automation or routing around Cursor to model provider APIs. Every enterprise team that builds its automation layer on OpenAI or Anthropic instead of Cursor creates a future entrenchment risk. A versioned headless API or MCP server is a prerequisite for capturing this persona before that entrenchment solidifies, and the window is narrowing as OpenAI's Windsurf acquisition accelerates their own API surface development.

**Critical Assessment**

Cursor's product is precisely matched to the Senior / Staff Developer's functional JTBD, and the PLG growth to est $100M+ ARR constitutes credible revealed-preference evidence that this job is real and valued at price. The structural problem is that the two personas controlling enterprise deal closure - the Security / Compliance Lead and the CTO requiring quantified ROI - are both systematically underserved by the current product. The Security JTBD has no available switching trigger with Cursor's current architecture: the absence of on-prem or private VPC deployment is a product roadmap gap, not a positioning or sales problem. The CTO JTBD requires third-party velocity benchmarks at procurement-grade specificity that do not yet exist publicly. Cursor risks solving the developer experience job better than anyone in the market while leaving the enterprise conversion jobs structurally unmet - a combination that caps ARR expansion below what a $9B valuation requires.

**Sources**

Jobs to Be Done framework:
- [Know Your Customers' Jobs to Be Done](https://hbr.org/2016/09/know-your-customers-jobs-to-be-done) - Christensen JTBD structure applied throughout

Product and competitive context:
- [Cursor product surface and agent-mode documentation](https://cursor.com) - capability assessment for agentic and headless API gaps
- Prior module outputs (ICP, TAM, Initial Framing) - persona definitions, fit scores, ARR anchor, competitive positioning, and 12-month agentic window framing
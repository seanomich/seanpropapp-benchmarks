**Selected personas for JTBD deep dive** (B2B rule: 2 Buying Office, 2 User, 1 flex)

1. **VP Eng / CTO** (Buying Office) - owns the budget line and the throughput mandate; the economic buyer who must justify spend against "free" Copilot.
2. **Platform / DevEx Lead** (Buying Office + power user) - the rollout, governance, and measurement owner; the persona that makes land-and-expand real.
3. **Senior / Staff Engineer** (User) - the flagship daily user and primary bottoms-up adoption driver on large repos.
4. **Prosumer / individual dev** (User) - the self-serve beachhead that seeds enterprise demand at near-zero CAC.
5. **Agentic Tool Builder / Integration Eng** (Agentic, flex) - small today but the strategic flank where model-provider CLIs disintermediate; included to stress-test programmatic defensibility.

CISO/Procurement is excluded from the deep dive as a gatekeeper rather than a job-holder, but its veto power recurs in the switching triggers below.

**JTBD Analysis Table**

| Persona | Primary JTBD | Emotional/Social JTBD | Current Workaround | Switching Trigger |
|---|---|---|---|---|
| VP Eng / CTO | When I face flat headcount and rising roadmap pressure, I want a sanctioned AI tool that measurably lifts output, so I can ship more without growing the team. | Eliminate fear of betting on a startup that gets crushed by Microsoft; be seen as a decisive modernizer, not a reckless spender. | Copilot Business bundled with existing GitHub/MS estate; ad hoc Pro seats expensed by teams. | Proof of throughput gain Copilot cannot match, plus a defensible answer to "why not the free bundle" for the board. |
| Platform / DevEx Lead | When I roll AI tooling org-wide, I want SSO, admin policy, and usage analytics, so I can govern adoption and prove ROI. | Avoid being blamed for a security gap or shelfware; be the leader who operationalized AI credibly. | Manual seat management, homegrown dashboards, Copilot admin console where already deployed. | Enterprise controls reach parity (audit logs, granular policy, residency) so the rollout passes security review. |
| Senior / Staff Engineer | When I work across a large multi-file codebase, I want codebase-aware agentic edits that hold context, so I can stay in flow and cut grunt work. | Eliminate frustration of brittle, context-blind autocomplete; be seen by peers as the engineer who ships fast and clean. | Copilot autocomplete plus ChatGPT/Claude in a browser tab, copy-pasting context manually. | A demonstrably better agent on real repos; conversely, a model-provider CLI (Claude Code, Codex) closing the quality gap pulls them away. |
| Prosumer / individual dev | When I code on side or early projects, I want fast, cheap, low-friction AI assistance, so I can build quickly without setup overhead. | Feel ahead of the curve; signal craft and modernity to a developer community that prizes the best tools. | Free Copilot tier, free model chat interfaces, open-source extensions. | Price increases or usage caps that make the tool feel expensive relative to free/bundled alternatives. Highly elastic. |
| Agentic Tool Builder | When I automate workflows beyond the editor, I want to invoke Cursor agents via API/CLI in CI/CD and internal platforms, so I can embed AI coding into pipelines. | Avoid being locked into a GUI that blocks automation; be seen as building durable infrastructure, not toy scripts. | Model-provider APIs (Anthropic, OpenAI) and native CLIs wired directly; scripts around raw LLM calls. | A robust, governable Cursor agent API; absent that, they default to model-provider CLIs that are natively programmatic. |

**Agentic/Integration Note:** The Agentic Tool Builder's job is only servable if Cursor exposes a first-class, governable programmatic surface (stable agent API, CLI, auth/policy hooks, CI/CD integration). If the product remains primarily a GUI IDE, this job is satisfied entirely by model-provider CLIs (Claude Code, Codex), which are natively programmatic and structurally advantaged on model cost. The strategic risk is not lost IDE seats but ceding the automation substrate layer, where the next wave of value accrues, to the very labs that supply Cursor's models.

**Critical Assessment**

The functional jobs Cursor serves best (flow-state multi-file editing for the Senior/Staff Engineer, frictionless onboarding for the Prosumer) are real and clearly the right problems for the user personas, which is why bottoms-up adoption compounds. The mismatch sits at the buying-office layer: the VP Eng's deepest job is not "better autocomplete" but "a defensible, secure, board-justifiable bet," and the Platform Lead's is "govern and prove it" - jobs where the still-maturing enterprise controls and the unanswered "why not the free Microsoft bundle" leave the primary job partially unmet. The most dangerous gap is the Agentic Tool Builder: this job is migrating value from the editor to the automation layer, and it is precisely where model providers, not Microsoft, can disintermediate Cursor by serving the job natively. Cursor is solving the right problem for users but is one layer short of fully solving it for the economic buyer and the emerging programmatic buyer, and those two gaps, not product quality at the editor, are where the investment thesis is most exposed.

Sources:
- Jobs To Be Done (Christensen): https://hbr.org/2016/09/know-your-customers-jobs-to-be-done - JTBD situation/motivation/outcome and switching-trigger framing
- Prior modules (ICP, Initial Framing, Market Sizing) - persona set, budget pools, and competitive disintermediation dynamics
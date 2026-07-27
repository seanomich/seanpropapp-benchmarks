**Selected Personas and Rationale**

1. VP Engineering / CTO: largest budget holder; final sign-off authority; highest ROI accountability to board
2. Engineering Manager: simultaneous buyer and daily user; primary PLG-to-team conversion node
3. Senior Software Engineer: core end user; daily retention driver; product-market fit signal
4. CISO / Head of IT Security: active deal gatekeeper; unresolved security blockers are the primary enterprise stall point
5. Platform / Developer Tools Lead: agentic/integration persona; surfaces API surface requirements and enterprise toolchain depth

**JTBD Analysis Table**

| Persona | Primary JTBD ("When I... I want to... so I can...") | Emotional/Social JTBD | Current Workaround | Switching Trigger |
|---|---|---|---|---|
| VP Engineering / CTO | When I face headcount pressure, I want measurable developer throughput gains, so I can justify AI tooling ROI to the CFO and board | Fear of approving costly tooling with no velocity evidence; wants to be seen as the CTO who modernized the engineering culture | GitHub Copilot on existing M365 contract; internal benchmarking committees; consulting-led evaluations | Audited productivity benchmarks from comparable engineering orgs; trusted CTO peer reference calls |
| Engineering Manager | When my team is already expensing Cursor individually, I want to formalize at team tier, so I can standardize the environment and reduce review burden | Anxiety over tool sprawl and inconsistent dev environments; wants recognition as the manager who ships faster without adding headcount | Shadow Cursor Pro usage expensed individually; GitHub Copilot already licensed via M365 bundle | One sprint with measurable velocity gain demonstrable to VP Engineering; team billing simpler than individual expense reconciliation |
| Senior Software Engineer | When I am in a complex multi-file refactor, I want AI that understands full repo context, so I can maintain flow state without tab-switching | Relief from cognitive load of holding large codebases in memory; wants to be known as the engineer who ships clean code fast | GitHub Copilot in VS Code; ChatGPT in a browser tab alongside the editor; Claude API calls via terminal | Cursor Composer completes a multi-file task that Copilot fails on; zero-friction free trial removes activation barrier |
| CISO / Head of IT Security | When my team must approve an AI tool accessing production codebases, I want documented data controls and audit trails, so I can pass internal risk review without a security incident | Fear of being the CISO who approved the tool that caused a code leak; wants to be seen as enabling innovation rather than blocking it | Blanket AI tool ban pending vendor review; approving only M365 Copilot because Microsoft enterprise contracts are already cleared | SOC 2 Type II certification; privacy mode with explicit no-training opt-out; Cursor clears internal risk scoring above defined threshold |
| Platform / Developer Tools Lead | When I am integrating AI tooling into our CI/CD pipeline, I want documented MCP server APIs and stable extension points, so I can orchestrate Cursor programmatically without building brittle workarounds | Concern about building on an undocumented or rapidly-changing API surface; wants to be recognized as the person who future-proofed the dev stack | Custom GitHub Actions with Copilot CLI; internal LLM wrappers calling Claude or GPT-4 APIs directly; point solutions per pipeline step | Cursor publishes stable MCP documentation, a partner SDK, and reference implementations with explicit SLA commitments |

**Agentic/Integration Note**

The Platform / Developer Tools Lead persona reveals the risk of treating Cursor purely as a GUI product. As engineering organizations move toward automated code generation pipelines, programmatic API access becomes a procurement requirement, not a convenience. Cursor's MCP server support is early and underdocumented as of mid-2025; if Cursor cannot be invoked headlessly within CI/CD pipelines, enterprise platform teams will bypass it and build directly on model APIs (OpenAI, Anthropic, AWS Bedrock), and Cursor loses the enterprise platform layer to commodity API calls.

**Critical Assessment**

The JTBD analysis surfaces a structural tension in Cursor's business: the product solves the Senior Software Engineer's job exceptionally well (flow state, multi-file context, low-friction trial) but only partially addresses the jobs that control enterprise buying decisions. The VP Engineering needs auditable ROI metrics Cursor does not yet publish. The CISO needs a security posture Cursor is still building toward. The Engineering Manager needs a frictionless team conversion path from individually expensed Pro accounts - the path exists but requires manual procurement steps that break PLG momentum.

The deeper investor concern: Cursor's primary JTBD (accelerate individual developer throughput) is precisely the job GitHub Copilot, Amazon Q, and every IDE vendor are racing to replicate. Superior multi-file context and Composer are a product lead, not a durable moat. If Microsoft ships equivalent context handling inside VS Code, the Senior Software Engineer switching trigger evaporates. The jobs that would create stickier enterprise lock-in (CI/CD integration, security compliance, team knowledge graph) are the ones Cursor has not yet solved. Cursor is winning the individual developer job. It has not yet won the enterprise buyer job - and that is where the ARR that justifies a $9.25B valuation must come from.

**Sources**

JTBD Framework
- [Jobs To Be Done (HBR)](https://hbr.org/2016/09/know-your-customers-jobs-to-be-done) - Christensen JTBD framework applied to persona selection and job statement structure

Prior Module Outputs
- ICP and Personas module - persona definitions, pain points, and buying influence carried forward verbatim
- Initial Framing module - competitive set and pricing structure referenced in switching trigger and workaround analysis
- Market Sizing module - segment definitions used to weight persona prioritization by budget pool
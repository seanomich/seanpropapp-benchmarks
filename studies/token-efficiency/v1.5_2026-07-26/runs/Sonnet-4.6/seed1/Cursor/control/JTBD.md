**Selected Personas for JTBD Deep Dive**

| Persona | Selection Rationale |
|---|---|
| VP Engineering / CTO, SMB-Mid | Controls tooling budget; PLG-to-enterprise conversion runs through this role |
| Senior Software Engineer | Daily active user; product-market fit and internal advocacy originate here |
| Enterprise IT / Procurement Lead | Hard gate on Fortune 500 deals; resolving blockers unlocks highest contract tier |
| AI/ML Engineer | Highest ARPU per seat; fastest-growing segment within Cursor's target ICP |
| DevOps / Platform Engineer | Tests programmatic access gaps and signals agentic platform readiness |

**JTBD Analysis**

| Persona | Primary JTBD ("When I... I want to... so I can...") | Emotional/Social JTBD | Current Workaround | Switching Trigger |
|---|---|---|---|---|
| VP Eng / CTO | When I face headcount pressure, I want AI tooling that demonstrably lifts developer output, so I can justify the spend to the board without adding engineers | Fear of being outpaced by peers adopting AI faster; wants to be seen as the leader who modernized the engineering org | GitHub Copilot bundled with existing GitHub Enterprise; selective individual experiments | Board-ready productivity dashboard showing PRs merged, review time, and velocity per engineer; a peer CTO reference |
| Senior Software Engineer | When I'm navigating a large unfamiliar codebase, I want AI that understands cross-file context, so I can make confident changes without reading every dependency manually | Anxiety about shipping bugs from incomplete context; wants to be known as the engineer who ships fast and clean | Manual code search (grep, Find All References), reading docs, asking senior colleagues | Cursor Tab accurately predicting multi-file edits; a trusted peer engineer recommendation |
| Enterprise IT / Procurement Lead | When I'm evaluating org-wide AI tooling, I want verified SOC 2, data residency, and IP protection controls, so I can approve the vendor without creating a security audit finding | Fear of being the person who approved a tool that leaked proprietary source code; wants to be seen as thorough and risk-aware | GitHub Copilot Enterprise: mature compliance posture, Microsoft indemnification, existing trust relationship | Cursor matching GitHub Copilot Enterprise's compliance posture and delivering a security review package that clears internal audit without customization |
| AI/ML Engineer | When I'm iterating on model training pipelines and prompt scaffolding, I want AI assistance that understands ML framework conventions, so I can move from experiment to production code faster | Frustration that generic completion misses ML-specific idioms; wants to ship production ML features, not just notebooks | Copilot (adequate for Python, weak on ML patterns); ChatGPT for architecture guidance; manual documentation lookup | Measurably better context retention across multi-file ML projects; native notebook support reducing friction vs. VS Code |
| DevOps / Platform Engineer | When I'm automating infrastructure-as-code and CI/CD pipelines, I want agentic AI that executes multi-step tasks reliably without supervision, so I can reduce toil and focus on architectural decisions | Anxiety about autonomous AI breaking production pipelines; wants to be seen as an innovator who adopts automation safely | Manual scripting; GitHub Actions templates; Terraform registry modules; Copilot for individual file edits | Agentic mode demonstrating reliable multi-file execution with rollback capability and clear change audit trails |

**Agentic/Integration Note**

The DevOps / Platform Engineer persona requires a programmatic API surface so Cursor's agentic capabilities can be triggered from within CI/CD pipelines without manual IDE interaction. Cursor currently lacks a stable headless or unattended invocation model, which forces this persona to revert to scripted workarounds or competitor tools for automated workflows. If Cursor does not ship a programmable agent API within 12-18 months, this segment defects to whichever tool first delivers reliable agentic automation at the command line or pipeline layer - a gap Claude Code and emerging CLI-native agents are already positioning to fill.

**Critical Assessment**

Cursor's product addresses the Senior Software Engineer's functional JTBD with high fidelity, but that is not the persona controlling the largest budget or the longest contract horizon. The VP Engineering / CTO persona needs board-ready productivity metrics and ROI reporting to pull the buying trigger, and Cursor currently lacks that analytics layer, leaving the most financially significant conversion mechanism unaddressed. Enterprise IT / Procurement is a hard binary gate: GitHub Copilot Enterprise gives procurement teams a compliance-verified default with Microsoft indemnification, and no amount of superior user experience clears that gate until Cursor achieves comparable compliance depth. The AI/ML Engineer and DevOps personas together signal that Cursor's long-term defensibility requires agentic platform maturity and programmatic extensibility, yet these are the capabilities farthest from production-grade. The most dangerous investor assumption in this analysis is that developer love translates directly to enterprise contract momentum; the JTBD evidence shows Cursor is solving the right problem for users but not yet for buyers, and those are distinct populations with different switching triggers, different veto power, and very different deal sizes.

**Sources**

- [Jobs To Be Done - HBR](https://hbr.org/2016/09/know-your-customers-jobs-to-be-done) - Christensen JTBD framework applied to persona analysis
- [Stack Overflow Developer Survey 2024](https://survey.stackoverflow.co/2024/) - developer population, tool adoption patterns, and VS Code share informing persona prioritization
- Prior modules (ICP, Initial Framing, Market Sizing) - persona definitions, fit scores, and competitive context used to rank and select personas for JTBD deep dive
- [Hidden Revenue Leaks - Sean O'Neill](https://www.linkedin.com/pulse/hidden-revenue-leaks-test-your-assumptions-sean-o-neill/) - framework for distinguishing stated JTBD from validated behavioral evidence, applied in Critical Assessment
**Selected Personas for JTBD Deep Dive**

Five personas selected using B2B rules (2+ Buying Office, 2+ User, 1 remaining). The fifth slot goes to the CISO rather than the Platform/DevOps Engineer because enterprise compliance is the primary deal gate and is more material to the investor defensibility question than the agentic API surface at this stage.

1. **VP Engineering / CTO, Mid-Market** (Buying Office) - controls the enterprise rollout decision and sits closest to the largest per-deal budget pool
2. **Engineering Manager, SMB** (Buying Office + User) - direct owner of team tooling budget; primary driver of PLG expansion within organizations
3. **Senior Developer / Tech Lead** (User) - highest Cursor fit at 5/5; the organic adoption engine and internal champion who pulls enterprise deals bottom-up
4. **Individual Developer / PLG** (User) - top-of-funnel volume; price sensitivity and Copilot bundling are the primary churn signal
5. **CISO / Head of IT Security** (Buying Office) - enterprise veto holder; compliance gap is the single largest barrier to large enterprise ARR conversion

**JTBD Analysis**

| Persona | Primary JTBD ("When I... I want to... so I can...") | Emotional/Social JTBD | Current Workaround | Switching Trigger |
|---|---|---|---|---|
| VP Engineering / CTO, Mid-Market | When I'm under board pressure to demonstrate AI adoption, I want a deployable AI coding environment with measurable velocity data, so I can show results without backing a startup that fails | Fear of a high-profile tooling failure; wants to be the leader who made a smart, defensible bet rather than a naive one on an unproven vendor | GitHub Copilot pilot (lower perceived risk due to Microsoft backing); unmanaged individual subscriptions | Published velocity benchmarks from comparable companies; SOC 2 attainment that neutralizes the startup vendor-risk narrative |
| Engineering Manager, SMB | When my team is spending cycles on boilerplate and context-switching, I want a single AI-native environment for multi-file tasks, so I can ship more features without adding headcount | Anxiety about losing developers to better-tooled competitors; wants to be the manager who invests in the team's effectiveness | Individual Copilot or Tabnine subscriptions expensed separately; ChatGPT in browser alongside the editor | A star developer demonstrates materially faster output; Business tier pricing justifies the spend vs. adding a contractor |
| Senior Developer / Tech Lead | When I'm working across multiple files in a large codebase, I want an AI that understands full project context, so I can implement features correctly without re-explaining architecture | Frustration with hallucinated suggestions that don't fit the codebase; wants to be the developer who mastered AI augmentation before peers | GitHub Copilot for line completion; ChatGPT in a separate browser tab; manual context copy-paste between tools | Agent mode completes a multi-file task correctly end-to-end; Composer reduces a 2-hour implementation to under 20 minutes |
| Individual Developer / PLG | When I'm learning a new framework or debugging an unfamiliar codebase, I want context-aware AI assistance, so I can move faster without hours of Stack Overflow searching | Fear of falling behind AI-augmented peers; wants to feel like a 10x developer - an aspirational identity in developer culture | Free GitHub Copilot tier; Claude.ai or ChatGPT in browser; VS Code AI extensions | Employer starts paying for Pro tier; or a capability gap with Copilot becomes undeniable on a real task |
| CISO / Head of IT Security | When evaluating a developer tool for enterprise rollout, I want assurance that code stays in our environment and AI interactions are auditable, so I can approve it without creating a compliance liability | Fear of a breach traced to a tool they personally approved; wants to be the security leader who enabled innovation safely, not the one who blocked it | Blanket ban on AI coding tools; or mandating Tabnine's on-premises deployment | Cursor achieves SOC 2 Type II, VPC deployment, and full audit logs; peer CISOs at comparable firms approve it without incident |

**Critical Assessment**

The JTBD analysis reveals a structural mismatch between where Cursor's product is strongest and where the largest revenue opportunity sits. The Senior Developer's job - AI with deep codebase context and multi-file awareness - is solved well today, and this persona is effectively already won. The problem is that winning developers does not automatically convert to enterprise contract value.

The VP Engineering's primary job is not "give my team the best AI tools." It is "demonstrate AI adoption without backing a startup that fails in 18 months." GitHub Copilot solves this job adequately, even with an inferior product experience, because Microsoft's backing eliminates the vendor risk narrative entirely. Cursor must solve a trust and continuity job alongside the product job - these are separate challenges with separate remedies.

The CISO row makes the constraint concrete: no product capability closes an enterprise deal when SOC 2 Type II, audit logs, and VPC deployment are absent. Cursor's PLG motion reaches developers efficiently but stalls at the compliance checkpoint on every large enterprise account. For investors, the critical question is not whether the product is superior for power users (it clearly is) but whether the compliance and enterprise trust stack can be built fast enough to convert developer enthusiasm into enterprise contract value before Copilot or Windsurf close the feature gap.

**Sources**

JTBD Framework
- [Know Your Customers' Jobs to Be Done](https://hbr.org/2016/09/know-your-customers-jobs-to-be-done) - Christensen, Hall, Dillon, Duncan, HBR 2016; functional, emotional, and social job dimensions applied throughout the table

Prior Module Context
- ICP and Personas module (this session) - persona definitions, Cursor fit ratings, budget ownership, and key pain points informing all five JTBD rows
- Initial Framing module (this session) - Cursor product and competitor landscape providing workaround and switching trigger evidence
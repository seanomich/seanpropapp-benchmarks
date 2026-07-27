**Top 5 Personas Selected for JTBD Deep Dive**

1. **VP Engineering (Buying Office)**: Owns $10-50K discretionary budget for dev tools; experiences acute hiring/onboarding friction as team scales from 5 to 20+ engineers; directly accountable for engineering velocity and headcount efficiency.

2. **Enterprise Security/Compliance Officer (Buying Office)**: Controls procurement gates for enterprise deals (18-36 month cycle, $100K+); requires SOC 2, audit logging, data residency compliance; slow but critical decision-maker.

3. **Senior Developer / Tech Lead (User)**: Spends 30-40% of time on code review, mentoring, and context-switching; highest daily usage intensity; measurable pain point (code quality, onboarding burden) that Cursor directly addresses.

4. **Venture-Backed CTO / Founder (User)**: Limited headcount competing on velocity; fastest procurement cycle; highest adoption willingness and network effect; willing to evangelize; represents highest-likelihood early revenue.

5. **Platform Engineer / DevTools Owner (Integration User)**: Emerging persona (12-month trend) responsible for integrating Cursor into internal developer platform and agentic workflows; requires stable API and telemetry; represents enterprise platform-layer opportunity.

---

| Persona | Primary JTBD ("When I... I want to... so I can...") | Emotional/Social JTBD | Current Workaround | Switching Trigger |
|---------|------|------|------|------|
| **VP Engineering** | When my team grows from 5 to 20+ engineers, I want to maintain shipping velocity without proportional hiring, so I can hit OKRs and grow the business efficiently | Avoid being seen as the bottleneck; want peer recognition for scaling velocity, not just headcount | Weekly code review batches, senior mentors paired with juniors, longer onboarding period (6-12 weeks), hiring more mid-level reviewers | Documented 20-30% reduction in PR cycle time; easy license management across 30-50 seats; proven cost-per-velocity improvement vs hiring; ROI visible within 90 days |
| **Enterprise Security/Compliance Officer** | When evaluating new developer tools, I want SOC 2 Type II certification, audit logging, and data residency controls, so I can approve vendor adoption without compliance risk | Seen as pragmatic risk manager, not innovation blocker; avoid being the "no" person | 18-24 month vendor security assessments, extensive RFP process, custom data-residency audits, legal review cycles | SOC 2 Type II baseline + current audit, audit logging, VPC deployment option, Data Processing Agreement, clear data retention/residency policy, enterprise support SLA |
| **Senior Developer / Tech Lead** | When juggling code review, mentoring, and shipping my own work, I want AI that understands my codebase and automates routine refactors, tests, and docs, so I can focus on architecture and unblock the team | Feel like an expert solving hard problems, not burned out by tedious tasks; peers see me as someone who ships quality and elevates the team | Batch code reviews (weekly), lint/format automation, manual test writing, skip documentation, block deep work at night, pair with juniors on routine tasks | AI with true codebase understanding (20-50K LOC), generates tests that pass without revision, chat feels like pairing with a smart peer, integrates with GitHub/Slack, understands team's coding standards |
| **Venture-Backed CTO / Founder** | When I have 10-15 engineers but need to outpace larger competitors, I want an AI pair programmer that matches my team's velocity and coding taste, so I can compete on speed without hiring | Founder who gets more from lean resources than competitors; fear of being outpaced; peer recognition for doing more with less | Free or low-cost alternatives (Copilot, Codeium), heavy pair programming, internal coding patterns, community support (Discord, GitHub), some manual off-hours work | Free/low-cost tier that works immediately, community feel like a peer network, public proof points (case studies from Cursor-using startups shipping faster), frictionless adoption (works with existing stack) |
| **Platform Engineer / DevTools Owner** | When building internal developer platform services, I want Cursor to expose a stable API for agentic workflows and structured telemetry, so I can orchestrate AI-assisted development across the platform | Seen as someone who shipped tools the org depends on; fear of tool fragmentation and unmanaged LLM sprawl across teams | Custom CLI wrappers around Cursor, manual telemetry sidecars, manage Copilot/Codeium/custom agents separately, adoption tracking via surveys not data | Public API (chat, completions, codebase indexing), structured telemetry (usage, latency, cost), documented agent workflow support, integration documentation, dedicated platform success contact |

---

**Agentic/Integration Note**

As AI-native workflows move from individual developers to platform orchestration (agents coordinating multiple tools, fleet governance, compliance reporting), Cursor's lack of a public API becomes a structural gap. Competitors like Codeium and JetBrains are moving toward agent-ready APIs and telemetry infrastructure. Without programmatic access, Cursor cannot be embedded in internal workflows, reducing defensibility as enterprises scale agentic development patterns. This is not a near-term threat (adoption is nascent), but it is a 12-18 month positioning gap.

---

**Critical Assessment**

Cursor is solving a secondary job, not the primary one. For VP Engineering, the primary job is scaling team culture and reducing onboarding friction - an IDE doesn't solve organizational hiring and mentoring challenges. For Senior Developers, the primary job is architectural decision-making and team leadership; Cursor addresses the execution layer (code generation, test writing), not the strategy layer. For Security, Cursor creates a compliance job (auditing LLM data handling) rather than solving one. For Platform Engineers, Cursor is a consumer product being forced into a platform role - a fundamental mismatch that API alone won't fix. The risk is that Cursor excels at a tertiary optimization (faster individual coding speed) while missing the organizational optimizations these personas actually care about (team velocity, hiring efficiency, compliance risk). This gap becomes critical when selling to budget holders (VP Engineering, Security) whose ROI requirements focus on organizational impact, not individual developer productivity.

---

**Sources**

- Clayton M. Christensen, "Know Your Customers' Jobs-to-Be-Done," *Harvard Business Review*, September 2016
- https://hbr.org/2016/09/know-your-customers-jobs-to-be-done
- Cursor ICP and Market Sizing modules (prior analysis)
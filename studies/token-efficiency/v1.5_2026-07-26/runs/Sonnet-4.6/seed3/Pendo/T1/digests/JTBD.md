**PERSONAS** (5; B2B rule: 2 Buying Office, 2 User, 1 Additional)
- VP Eng/CTO — Buying Office; controls LaunchDarkly spend; go/no-go authority
- VP Product/CPO — Buying Office; controls Pendo spend; cross-sell thesis gatekeeper
- Product Manager — User; primary Pendo operator; owns day-to-day rollout decisions
- Software/Release Engineer — User; daily LaunchDarkly operator; production adoption gatekeeper
- Platform/DevOps Engineer — Additional; controls pipeline architecture

**JTBDs & SWITCHING TRIGGERS**
- CTO: instant per-feature rollback → uptime SLAs without slowing cadence. Trigger: production incident from big-bang release OR board mandate for trunk-based dev
- CPO: behavioral usage data tied to rollout state. Trigger: feature shipped at 100%, flatlined, no signal until quarterly business review
- PM: control rollout without engineering ticket. Trigger: full sprint required to expose feature to 5% of users
- Release Engineer: decouple release from deployment. Trigger: manual rollback took 4 hours vs. demonstrated 1-second flag flip
- DevOps: feature management at platform layer, self-service without bypassing guardrails. Trigger: CD mandate current tooling cannot support

**STRATEGIC JUDGMENTS (load-bearing)**
- Product personas (CPO, PM) hire for feature-exposure → behavioral-outcome loop = Pendo's core job
- Engineering personas (CTO, Release Eng, DevOps) hire to eliminate release risk = LaunchDarkly's core job
- **DECISION:** these are adjacent problems, not the same problem
- Combined platform defensible only if flag state changes trigger analytics segmentation in real time — not via manual export or separate dashboard
- If integration is shallow, cross-sell weakens; neither persona's primary job is "have fewer vendors"
- **Open investor question:** is the unified experimentation layer built and compelling today, or a roadmap commitment presented as present-tense?
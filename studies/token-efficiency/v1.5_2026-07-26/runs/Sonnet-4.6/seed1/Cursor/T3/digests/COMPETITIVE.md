**COMPETITIVE LANDSCAPE DIGEST**

**Vendor Map**
- **GitHub Copilot** (Direct): $10–39/user/mo; agent mode lags Cursor 12–18 mo; 90M enterprise GitHub seats available to bundle Copilot at $0 marginal cost
- **Windsurf/OpenAI** (Direct): acquired ~$3B May 2025; Free / ~$15 Pro; roadmap opaque post-acquisition
- **Amazon Q** (Adjacent): Free / $19/user/mo; near-zero differentiation outside AWS
- **Tabnine** (Direct): $12–39/user/mo; on-prem, zero egress; no agent mode; compliance-ceiling limits growth
- **Sourcegraph Cody** (Adjacent): $20–49/user/mo; poor end-dev UX; PLG vulnerability
- **Devin/Cognition** (Emerging): ~$500/mo/agent; reliability too low for autonomous production deployment today
- **Claude Code** (Emerging): ~$20–50/dev/mo; Anthropic = Cursor's primary model supplier — structural conflict if interests diverge
- **Cursor A** (current state): Free / $20 Pro / $40 Business; ~$100M ARR; no SOC 2 Type II; no data residency; thin enterprise admin controls
- **Cursor B** (target state): $60–100/user/mo + usage overage; requires simultaneous compliance build, enterprise sales motion, model independence

**Non-Vendor Threats**
- **DIY**: Medium; pricing pressure arrives ~12 mo; credible full replacement 24–36 mo
- **Agentic tools**: Medium → High by 2027; 12 mo risk = task-level pricing compression; 24–36 mo risk = completion/chat commoditization

**Decisions & Judgments**
- **Right to win**: Mid-market, VS Code-native, non-regulated, VP Eng controls tooling. Secondary: Platform/DevEx if MCP matures within 12 mo before Cody locks it
- **Critical gap 1**: SOC 2 Type II absence blocks est. $1.5B enterprise spend pool
- **Critical gap 2**: Single Anthropic/OpenAI API pricing change simultaneously erodes unit economics and product differentiation
- **Critical gap 3**: No field sales or CS capacity for contracts >$100K
- **Beachhead**: Mid-market SaaS/tech, 50–200 developers, non-regulated
- **Must-win requirement**: Build proprietary context/reasoning layer trained on cross-client developer behavior at scale. Tab completion and codebase chat commoditize within 18–24 mo as Copilot closes UX gap. Without this layer, Cursor is an API wrapper Microsoft can undercut at $0 incremental cost to 90M existing enterprise GitHub customers.
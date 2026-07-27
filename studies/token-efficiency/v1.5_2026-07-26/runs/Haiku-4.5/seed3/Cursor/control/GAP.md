**Gap Executive Summary**

The press release vision assumes Cursor evolves into an organizational platform with enterprise compliance, team collaboration, and platform APIs, supporting 500K+ individuals and 100K+ teams at $100-150M ARR by June 2028. Current reality (June 2026) is an individual-focused IDE with 150 customers, no enterprise security, no APIs, and 85% monthly churn on individuals. The gap is substantial: 18-24 months of parallel workstreams required to close it. Critical path: secure mid-market entry with SOC 2 and team admin by Q2 2027; ship platform APIs by Q4 2027; build organizational lock-in before speed advantage commoditizes (18-month window before Copilot parity).

**Minimum Sellable Product**

MSP is the minimum version customers actually pay for, not the full 2028 vision. For individuals, MSP exists today: proven 30-50% multi-file refactoring speed, integrated chat, model switching (Claude/GPT-4). For teams (the revenue lever), MSP requires: basic team admin (user management, shared workspace, audit logs), SOC 2 Type II certification, explicit data-privacy guarantee (no model training on customer code), and validation from 3-5 early-adopter pilots. Pricing: $20/mo individual; $500-5K team tier. Out of v1: HIPAA compliance, CI/CD APIs, real-time multiplayer code review, advanced integrations. These unlock expansion phases but are not required for initial credibility.

**Effort and Risk for Critical Gaps**

**Enterprise Security (SOC 2, admin controls, audit logs)** - Effort: L/XL. Risk: High. Without SOC 2, mid-market CISO approval gates block deals; sales faces 3-6 month approval cycles or abandons Core TAM entirely. Mid-market TAM collapses to startups only (60-70% revenue loss). Can we launch without it? No. This is non-negotiable for Core TAM credibility. Mitigation: parallel security workstream; target SOC 2 completion Q2 2027.

**Programmatic APIs (CI/CD and platform engineering)** - Effort: M/L. Risk: Medium. APIs unlock $50-100M TAM but aren't table-stakes for IDE adoption. Can we launch without APIs? Yes. Early pilots and startups don't need them. Risk if delayed: competitors capture platform engineering during 12-month window before we ship. Mitigation: transparent API roadmap; target beta Q4 2027.

**Multiplayer Workflows (real-time team code review, async refactoring)** - Effort: XL. Risk: Very High. Requires conflict resolution, persistent reasoning cache, model continuity across users - 6-9 month build. Can we launch without it? Yes. Start with simple team features (shared workspace, notifications); iterate based on pilot feedback. Risk: competitors build multiplayer first and lock org stickiness. Mitigation: early transparency on team roadmap; validate through pilots.

**What Can We Cut from v1? What's Non-Negotiable?**

**Non-Negotiable:** Individual IDE speed advantage (core claim), team tier with SOC 2 and admin, data-privacy guarantees, case studies proving 30-50% gains, model optionality (Claude + GPT-4), transparent compliance process.

**Cut from v1:** HIPAA compliance (2028 roadmap, driven by healthcare demand), programmatic APIs (phase 2, Q4 2027), real-time multiplayer code review (phase 2, Q2 2028), advanced integrations (iterative), global scale (focus English-speaking markets first).

**Gray Zone:** (1) SSO/advanced RBAC - may be needed for 200+ seat orgs; validate with Core TAM interviews. (2) Custom model training - requested by large customers; effort/ROI unclear. (3) Offline support - power users want it; validation needed.

| Press Release Claim | Current Reality | Gap Severity | Action Required |
|---|---|---|---|
| 500K+ individuals, 100K+ teams, $100–150M ARR | 150 customers, 85% individual churn | Critical | Fix retention, lock teams before Copilot parity |
| Enterprise compliance (SOC 2, HIPAA) | No security module | Critical | Ship SOC 2 by Q2 2027; HIPAA post-v1 |
| Programmatic APIs for CI/CD | None | Major | API beta by Q4 2027; lower priority than compliance |
| Multiplayer workflows and real-time review | No team collaboration features | Major | Phase 2; start simple in v1 |

**Sources**

- Future Press Release (prior): vision claims and internal risk assessment
- Internal FAQ (prior): current product state and roadmap
- Market Sizing & TAM (prior): revenue targets and segment opportunity
- Sean O'Neill, "When Code Gets Cheap, What Comes After SaaS?": https://www.linkedin.com/pulse/when-code-gets-cheap-what-comes-after-saas-sean-o-neill-kfsve/
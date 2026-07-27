**Gap Executive Summary**
The press release (June 2028 vision) and Cursor today share one fully-shipped pillar: a best-in-class AI-native editor with high senior-engineer DAU and an est $1B run-rate. The gap is concentrated in three unshipped, load-bearing capabilities: hardened on-prem/sovereign deployment, a stable programmable agent surface (API/CLI/MCP), and reduced frontier-model dependence (owned models) that protects margin. This gap is significant but bounded: the editor is real revenue today, so the vision is an extension, not a rebuild. Critical path runs through on-prem certification (12-24 months) because it gates the regulated beachhead, the highest-ARPU SAM expansion, and the one moat providers structurally cannot match.

**Minimum Sellable Product (MSP)**
The minimum a governed-team customer pays for today, credibly:
- In: the AI-native editor (multi-file agentic authoring, Composer, tab); Teams/Business tier with SSO, seat and usage management, role/policy controls; privacy mode; signed DPAs; audit logging of AI/agent actions; SOC 2 Type II; cloud (single-tenant or VPC-isolated) deployment.
- Out: full air-gapped/sovereign on-prem; owned frontier-class models; mature headless CLI/MCP at provider parity; FedRAMP.
This MSP wins mid-market and scale-up VP Eng/CTO buyers (the est $3-4B-per-pool core), monetizes governance beyond per-seat, and is defensible enough to charge $50-250K ACV. It does NOT yet win the regulated/air-gapped est $2-3B segment, which the press release leans on. That is a deliberate phasing call, not a failure.

**Effort and Risk for Critical Gaps**

On-prem/sovereign deployment - **XL**. Risk: certification cost and per-deployment COGS erode the gross margin that is already the swing variable; long sales cycles delay payback. If not closed: v1 still launches credibly for cloud mid-market, but the regulated thesis and the strongest provider-proof moat are deferred, capping the exit multiple.

Reduced frontier-model dependence / owned models - **XL**. Risk: owned-model quality lags Anthropic/OpenAI, degrading the core editor experience and eroding the proven pillar while chasing the unproven one. If not closed: v1 launches fine (today's product depends on frontier models and still sells), but the investor defensibility crux (margin + provider commoditization) stays unanswered.

Programmable agent surface (API/CLI/MCP) - **L**. Risk: ceding the Platform/DevEx persona to Claude Code / Codex CLI, who hold a structural head start; absence is itself the switching trigger. If not closed: v1 is credible for human-in-editor teams, but the fastest-growing agentic use case migrates to provider-native CLIs.

Governance/audit at enterprise depth - **M**. Risk: parity-with-incumbent-bundle bar is high; partial governance reads as "not enterprise-ready." If not closed: cannot charge the cost-per-feature governance premium that differentiates from Copilot.

**Non-Negotiable for v1**
Best-in-class AI-native editor (the proven pillar); SSO, seat/policy management, usage visibility; audit logging of AI/agent actions; privacy mode, DPAs, SOC 2; cloud/VPC-isolated deployment. Without these the MSP is not credible to a governed-team buyer and customers will not pay above prosumer rates.

**Cut from v1 (defer to v2/v3)**
Full air-gapped/sovereign on-prem (v2, gates regulated segment); owned frontier-class models (v2-v3, the long margin play); FedRAMP-adjacent certs; mature headless CLI/MCP at full provider parity (begin in v1 as beta, harden in v2).

**Gray zone (flag for discussion)**
- Depth of the v1 agent surface: ship a beta CLI/MCP now to hold DevEx mindshare, or wait for parity and risk losing the persona? Recommend beta now.
- Single-tenant VPC as an "on-prem-lite" bridge to satisfy some regulated buyers before true air-gap ships. Could pull forward revenue but may dilute the sovereign positioning.
- How hard to invest in owned models in v1 vs orchestration-only. Capital-intensive; depends on verified gross margin diligence.

| Press Release Claim | Current Reality | Gap Severity | Action |
|---|---|---|---|
| On-prem/sovereign; code never leaves customer boundary | Cloud SaaS; on-prem is roadmap | Critical | Build (12-24mo cert path) |
| Reduced frontier dependence; predictable cost per feature | Quality and COGS hostage to Anthropic/OpenAI/Google | Critical | Build/Buy owned models |
| Every agent action logged, reviewable, policy-bound at enterprise depth | Partial governance; team-tier controls | Major | Build |
| CLI/programmatic agent access | Roadmap; trails provider-native CLIs | Major | Build (beta v1) |
| AI-native editor, force multiplier | Shipped; high DAU, est $1B run-rate | Minor | Maintain |

Applying IDEO's Desirability/Feasibility/Viability lens: desirability is proven for the editor (behavioral DAU evidence) and unvalidated for governance/on-prem; feasibility is the binding constraint (on-prem certification, owned models); viability hinges on gross margin after inference, the decisive unknown. v1 should ship where all three already align (the MSP) and sequence the XL bets behind validated demand.

Sources
- [IDEO Desirability/Feasibility/Viability](https://designthinking.ideo.com) - DFV lens applied to the gap between vision and shipped product.
- [Amazon Working Backwards](https://www.aboutamazon.com/news/workplace/working-backwards) - press-release-to-reality gap framing.
- [When Code Gets Cheap, What Comes After SaaS? (Sean O'Neill)](https://www.linkedin.com/pulse/when-code-gets-cheap-what-comes-after-saas-sean-o-neill-kfsve/) - value-beyond-free-code rationale for the owned-model and governance gaps.
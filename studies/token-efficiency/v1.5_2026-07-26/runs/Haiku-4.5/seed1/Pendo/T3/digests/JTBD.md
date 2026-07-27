# DIGEST: Jobs To Be Done — LaunchDarkly

## Personas (5)
VP/Head of Engineering | Platform/DevOps Engineer | Engineering Manager/Platform Lead | Software Architect/CTO | Integration/Platform Engineer

## Core Jobs by Persona
**VP/Head of Engineering:** Safe production deploys without incidents at scale/higher release frequency. Emotional: fast tech leader, anxious about incidents. Workaround: manual releases, spreadsheet tracking. **Trigger:** major incident from risky release OR competitors shipping faster with fewer outages.

**Platform/DevOps Engineer:** Fine-grained feature visibility/timing control. Emotional: smooth ops, frustrated by manual error-prone processes. Workaround: env vars, manual kill switches, alerting. **Trigger:** deployment outage from manual process OR frequency exceeds manual capacity.

**Engineering Manager/Platform Lead:** Safe progressive rollouts to reduce incidents, increase frequency. Emotional: recognition for enabling fast/safe culture, anxious about blame. Workaround: ad-hoc scripts, homegrown flags. **Trigger:** scaling 10→50+ engineers OR team-caused production incident.

**Software Architect/CTO:** Platform scaling with deployment velocity, CI/CD/observability integration. Emotional: visionary reputation, concerned about lock-in. Workaround: point tools, Kubernetes canary, manual integrations. **Trigger:** consolidating vendors OR approach unmaintainable at scale.

**Integration/Platform Engineer:** API-first flags with rich context for programmatic rollout management. Emotional: "made it work" engineer, frustrated by manual UI. Workaround: home-grown flags, multi-tool orchestration. **Trigger:** automation requirements exceed capability OR building AI/agent-driven deployment systems.

## Critical Decisions
1. **Convergence:** All 5 personas share functional job (progressive rollouts + fine-grained control) and emotional job (deployment confidence without sacrificing velocity).
2. **Agentic Shift (12 months):** Agents will safely rollout generated code via flags. LaunchDarkly's API maturity positions it well; however, tight Pendo coupling risks slowing API iteration.
3. **Two Material Risks:**
   - **Buyer-persona misalignment:** Pendo targets product teams; LaunchDarkly's budget authority = VP Engineering. Cross-sell success not yet validated.
   - **Commoditization:** Feature flagging increasingly commoditized. LaunchDarkly's defensibility = API depth, context-aware rollouts, operational reliability (NOT UI/analytics).
4. **Deal Thesis:** Capability acquisition (Pendo gains deployment infrastructure). Success requires preserving LaunchDarkly's engineering-first identity + validating cross-sell attach rates and sales-cycle compression early.
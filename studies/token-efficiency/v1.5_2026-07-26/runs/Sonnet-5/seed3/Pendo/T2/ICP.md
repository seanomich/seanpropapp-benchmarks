**ICP Definition**

Target organization: VC-backed or public software/SaaS companies, $50M-500M+ revenue, with separately staffed product management and engineering/release functions (the segmentation from Prompt 2's Enterprise SaaS and Mid-Market segments). Digital-native, North America/EMEA, using CI/CD pipelines mature enough to warrant dedicated feature-flag infrastructure rather than homegrown toggles.

Trigger events: existing Pendo customer renewal or expansion cycle (natural cross-sell moment); a build-vs-buy decision after outgrowing an internal flagging system; incidents caused by uncontrolled releases pushing engineering leadership to formalize progressive delivery; competitive displacement of Statsig or Optimizely during a re-platforming evaluation.

Budget holder: two distinct buying offices persist post-acquisition unless deliberately unified. Product budget (CPO/VP Product) funds Pendo today. Engineering budget (VP Engineering/CTO) funds LaunchDarkly. Whether these consolidate into one "product delivery" line is unverified (flagged as the top SAM risk in Prompt 2) and is the central go-to-market question this deal must answer.

**Personas Table**

| Persona (Role, Buy Influence) | Key Jobs & Pain Points | Pendo Fit (1-5) |
|---|---|---|
| CPO / VP Product (Buying Office, H) | Owns Pendo renewal budget; wants unified visibility into feature adoption and release impact without stitching together two vendors | 5 - direct existing budget owner, primary cross-sell beachhead per TAM |
| VP Engineering / CTO (Buying Office, H) | Owns LaunchDarkly budget; skeptical of PM-led vendor controlling release infrastructure; fears bundling degrades either product's roadmap focus | 2 - separate budget, no prior Pendo relationship, risk of resistance |
| Product Manager (Key User, M) | Wants to see which flagged features drive engagement/retention; currently correlates two disconnected dashboards manually | 5 - closes Pendo's long-standing "did this feature work" gap |
| Release/DevOps Engineering Lead (Key User, M) | Manages canary rollouts and kill-switches; needs low-latency flag evaluation, not analytics overhead | 3 - core LaunchDarkly workflow, indifferent-to-wary of Pendo integration |
| Platform Engineer / API Integrator (Agentic/Integration, M) | Embeds SDKs across services; evaluates vendor by API stability, SDK footprint, and uptime, not UI | 3 - technical fit unproven; integration depth still hypothetical |
| Agentic Tool Builder (emerging, L) | Builds AI agents that need to programmatically create/target flags or query feature adoption data via API | 2 - nascent; see below |

**Agentic Tool Builder relevance:** within 12 months, this persona is unlikely to be a meaningful revenue driver. Feature-flag APIs are well-suited to agentic orchestration (agents adjusting rollout percentages or targeting rules programmatically), and this is plausible within 12-24 months as a partial-displacement use case, but no evidence indicates deployed-at-scale adoption today. Treat as a product-roadmap signal, not a near-term buyer segment.

**Who Are We Missing?**

Two gaps in the current framing. First, security and platform-engineering teams (not just application engineering) increasingly govern release infrastructure at regulated enterprises (Prompt 2's highest-ACV, lowest-accessibility segment); their absence here understates the sales cycle complexity for that tier. Second, the assumption that PM and engineering personas share appetite for a bundled tool is untested: procurement teams at digital-native/fintech orgs already favor best-of-breed (Statsig, per Prompt 2), suggesting the "Buying Office adjacency" thesis may hold only within Pendo's existing base, not net-new logos.
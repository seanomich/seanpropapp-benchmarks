**ICP Definition**

Target organization: digital-native software company, est 200-5,000 employees, with both a dedicated product management function and a mature CI/CD engineering practice (a prerequisite for meaningful feature-flag usage). Primarily NA/EU, mid-market to enterprise, PLG-plus-sales GTM motion. Maturity signal: already paying for at least one of product analytics or feature management as a standalone tool, since greenfield category education is not this deal's near-term motion (per the SOM finding in [Market Sizing]).

Trigger events: vendor consolidation mandates during budget scrutiny; a product-engineering handoff failure (features shipped without adoption visibility, or flags left stale without usage data); and, notably, engineering teams standing up LLM-based features who need prompt/config management (LaunchDarkly's "AI Configs") alongside adoption tracking for those same features.

Budget holder: this is the deal's central ambiguity, not a settled fact. Pendo's spend is controlled by the CPO/VP Product; LaunchDarkly's by VP Engineering/CTO. The acquisition's success depends on collapsing these into a single "product operations" budget, typically owned by a CPO or joint product/engineering steering committee at the target account. Treat any claim that this convergence already exists as unverified.

**Personas Table**

| Persona (Role, Buy Influence H/M/L) | Key Jobs & Pain Points | Pendo Fit (1-5) |
|---|---|---|
| VP Engineering / Platform Lead (Buying Office, H) | Owns release risk and rollout velocity; pain is shipping safely without slowing deploys | 3 - strong for LaunchDarkly alone; unproven that this buyer values Pendo's analytics layer |
| CPO / VP Product (Buying Office, H) | Owns adoption and product-market fit signal; pain is validating features actually get used post-launch | 5 - core existing Pendo economic buyer |
| CTO (Buying Office, enterprise segment, M) | Owns platform consolidation and vendor spend; pain is tool sprawl across product and engineering orgs | 3 - plausible single-throat-to-choke buyer, but this budget owner is largely new for both companies |
| Product Manager (Key User, M) | Needs usage data tied to specific flagged rollouts to prioritize roadmap | 4 - direct extension of current Pendo workflow |
| Platform/DevOps Engineer (Key User, M) | Manages flag lifecycle, guarded releases, rollback safety | 3 - LaunchDarkly-native user with limited current reason to touch Pendo |
| AI/ML Engineer, "Agentic Tool Builder" (Agentic/Integration User, L today, rising) | Manages LLM prompt/model configs as flags; needs usage telemetry on model performance by cohort | 3 - high strategic upside, low proven adoption within 12 months; still an early, unvalidated use case |

**Who Are We Missing?**

Our assumption that "Head of Product Operations" is an emerging unified buyer may be premature; at most target accounts today, Product and Engineering still hold separate budgets and often separate vendor-selection processes, which is a real execution risk rather than a market-sizing one. We may also be underweighting Site Reliability Engineering (SRE) and DevOps platform teams as a distinct buying bloc for LaunchDarkly's progressive-delivery use case, independent of any product-analytics need. Finally, procurement/vendor-management stakeholders at Fortune 1000 accounts (the lowest-accessibility TAM segment) deserve separate persona treatment given their gatekeeping role in the non-software enterprise segment.

Sources
- [Market Sizing & TAM] and [Initial Framing] prior module outputs: basis for segment prioritization, budget-holder ambiguity, and confirmed unknowns.
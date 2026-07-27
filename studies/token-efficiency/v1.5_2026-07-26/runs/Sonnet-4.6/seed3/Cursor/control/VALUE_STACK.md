The value stack maps where value is created and captured across every layer of the technology ecosystem serving Cursor's ICP, from cloud compute through the daily coding tools engineering teams use.

| Value Stack Layer | Cursor's Role | Current Value Capture | 24-Month Outlook |
|---|---|---|---|
| Engineering Teams / Enterprise Buyer | Target buyer and end customer | Pays est $300-$480/user/year; receives velocity, onboarding acceleration, and throughput | Winner - software creation demand expands as code costs fall |
| In-House AI Integrations (Direct API Calls, Custom Scripts) | Displaced by Cursor for most teams | Near-zero cost; high maintenance burden; limited capability ceiling | Loser - good-enough AI tools eliminate appetite for fragile DIY integrations |
| Dev Consultancies / DevOps Integrators | Adjacent; not direct competition | Margins on AI tooling implementation and migration | Loser - AI reduces implementation complexity and billable hours per project |
| Incumbent Developer Platforms (GitHub, JetBrains) | Primary direct competitors | GitHub: est $2B+ developer services; JetBrains: est $400M ARR | Holds-to-Winner: GitHub's enterprise distribution is structural; JetBrains holds JVM-shop inertia |
| Code Repository and Version Control (GitHub, GitLab) | Cursor depends on it; does not compete | GitHub: dominant; GitLab: est $600M ARR | Holds - code hosting moat is structural and uncontested |
| AI-Native Coding Environments (Cursor, Windsurf, Devin) | **Cursor's current position** | Cursor: est $200M ARR; Windsurf acquired by OpenAI for est $3B | Holds short-term; Winner only if proprietary data flywheel is built before model providers close the gap |
| Commodity Autocomplete / Legacy IDEs (Tabnine, basic VS Code extensions) | Displacing this layer | Tabnine: est $50M ARR; VS Code base: free | Loser - pricing power collapses as frontier completions become table stakes |
| Model API Providers (Anthropic, OpenAI, Google) | Cursor's primary supplier and an emerging competitor via Claude Code and Windsurf | Anthropic: est $1B+ ARR; OpenAI: est $3.4B ARR (2024, widely reported) | Winner regardless of IDE outcome - margin captured at every layer above them |
| Cloud Compute (AWS, Azure, GCP) | Cursor runs on it; no direct relationship | AWS: est $100B ARR; Azure: est $70B+ | Holds - commodity compute; demand rises with total AI adoption |

**Where Cursor sits:** Cursor is a Focused Application (AI-native startup) play today, not yet Vertical SaaS with Real Moats. It sits one layer above commodity autocomplete and two layers below the foundation models it depends on - structurally squeezed by commoditizing completions below and by model providers competing directly in the IDE layer above (Claude Code, Windsurf).

**Code Cost Curve Impact on This Proposition**

The Code Cost Curve is the observed trend of the cost to produce equivalent code output halving approximately every 12 months, driven by GenAI coding tools. See [When Code Gets Cheap, What Comes After SaaS?](https://www.linkedin.com/pulse/when-code-gets-cheap-what-comes-after-saas-sean-o-neill-kfsve/)

**What gets cheaper:** File-level autocomplete is already commoditized. Repository-wide context completion is commoditizing within 12 months as GitHub Copilot ships codebase indexing. Basic inline chat, code explanation, and single-function generation are approaching zero marginal cost. Any competitor with frontier model API access can replicate est 70-80% of Cursor's functional surface area within 12 months.

**What gets more valuable:** Three assets harden as everything else softens. First, proprietary training data from real developer sessions across thousands of production codebases - the one input no model provider can replicate without Cursor's cooperation. Second, enterprise compliance infrastructure (SOC 2 Type II, written IP indemnification, data residency) - not a feature but an institutional relationship that takes years to build. Third, editor UX depth and workflow habit formation, where two years of daily use creates switching friction that completion quality alone cannot replicate.

**Timeline pressure:** The 12-18 month window is decisive. If GitHub Copilot closes the repository-context gap and Cursor's only moat remains "better codebase reasoning," the architecture advantage becomes a preference rather than a barrier. Proprietary fine-tuning infrastructure and enterprise compliance packaging must be operational before that window closes, or the current valuation multiple compresses.

**Winners and Losers (1-3 Year Horizon)**

**Winners:** Foundation model providers (Anthropic, OpenAI, Google) - margin captured regardless of which IDE prevails, demand compounding with total software creation. Cloud infrastructure follows the same logic. GitHub - if it ships repository-wide context quality before Cursor locks in enterprise relationships; GitHub's enterprise distribution is a structural advantage no PLG motion replicates at equivalent speed.

**Losers:** Commodity autocomplete tools and legacy IDEs - pricing power collapses as frontier quality becomes table stakes. Dev consultancies whose value was implementation complexity - AI reduces that complexity and billable hours directly. Near-term wage pressure on junior and mid-level developers is real: not displacement at scale within 1-3 years, but compression in entry-level hiring rates as AI augmentation reduces hours required per feature shipped.

**Cursor:** Transitional. UX quality winner for 12-18 months. Structurally at risk without the data flywheel and compliance infrastructure that convert a UX lead into institutional switching costs.

**Jevons Paradox Assessment**

The Jevons Paradox is an economic principle stating that as technological progress increases the efficiency of resource use, total consumption of that resource tends to increase rather than decrease. See [Jevons paradox on Wikipedia](https://en.wikipedia.org/wiki/Jevons_paradox).

Cheaper code means more software gets built - developer tooling demand expands. The question is whether Cursor captures that expanding surplus or watches it flow to model providers and cloud infrastructure above it in the stack.

Today Cursor sits closer to commodity-pressure than surplus-capture: a subscription tool delivering AI code completion where the underlying capability commoditizes faster than switching costs accumulate. More developers adopt AI tools (Jevons demand expansion), but without a proprietary model quality advantage, pricing pressure pushes toward Copilot's $10-$20/month floor rather than holding at $40/month Business or growing toward $500K enterprise contracts.

The surplus-capture mechanism is the proprietary fine-tuned model trained on Cursor's unique observation of millions of real developer sessions - the asset that rises in value as total demand expands, because the data compound faster than any new entrant can replicate from scratch. Without that flywheel, Cursor is an airline in a growing travel market: more passengers, structurally declining yield per seat.

To shift toward surplus capture: consent infrastructure for training data deployed within 6 months, first proprietary fine-tuned model in production within 18 months, enterprise compliance packaging complete within 12 months. Together these convert a UX preference into an institutional lock-in that persists as code costs fall further.

**Sources**

- [When Code Gets Cheap, What Comes After SaaS? - Sean O'Neill](https://www.linkedin.com/pulse/when-code-gets-cheap-what-comes-after-saas-sean-o-neill-kfsve/) - Code Cost Curve definition, Value Stack framework, surplus-capture vs. commodity-pressure spectrum
- [Jevons paradox - Wikipedia](https://en.wikipedia.org/wiki/Jevons_paradox) - definition and framing applied in Part D
- Prior module outputs (Initial Framing, Competitive Landscape, JTBD, Gap Analysis, Positioning) - all value capture estimates, competitive positions, and timeline claims grounded in established analysis
- Anthropic and OpenAI ARR estimates: Bloomberg, The Information (2024-2025, widely reported)
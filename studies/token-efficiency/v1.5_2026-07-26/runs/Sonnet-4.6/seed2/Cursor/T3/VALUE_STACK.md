The value stack maps where value is created and captured across the software development tooling ecosystem serving Cursor's ICP: software engineering teams at growth-stage and enterprise companies evaluating AI coding environments.

Today's value chain routes enterprise engineering budget through repositories and CI/CD platforms (GitHub, GitLab, Atlassian), model providers (OpenAI, Anthropic), cloud infrastructure, and AI-native coding environments before reaching the developer at the keyboard.

| Value Stack Layer | Cursor's Role | Current Value Capture | 24-Month Outlook |
|---|---|---|---|
| Enterprise Engineering Budget (CTOs, VP Engs) | Primary buyer; pays $40/user/mo to custom ACV | Pays est $240/yr/dev (SMB) to $500K+/yr (enterprise); captures velocity uplift worth 40%+ more features per quarter at same headcount | Winner: more code to ship, larger tool budgets |
| In-House Dev Tooling Teams | Displacement target; agent-mode makes internal GPT wrapper build case unjustifiable | Low; occasional internal wrappers at 200+ dev orgs | Loser: build-vs-buy calculus widens as Cursor capability compounds |
| Codebase Repository + CI/CD (GitHub, GitLab, Atlassian) | Adjacent today; future CI integration point | GitHub: est $2B ARR; Atlassian: est $4B ARR; deep switching cost via commit history and PRs | Holds short-term; at risk if Cursor ships persistent indexing and CI/CD hooks |
| AI-Native Coding Environments (Cursor, Windsurf) | Cursor is the primary player at this layer | Cursor: est $100M+ ARR; combined market est $150-250M ARR today | Winner if stateful indexing ships; Loser if stateless and Copilot bundling wins |
| Bundled AI Code Completion (Copilot, JetBrains AI) | Direct competitor; weaker on context depth and agent-mode | Copilot: est $1B+ ARR; near-zero marginal cost via M365 bundle | Loser on pricing power; Holds via Microsoft enterprise distribution |
| AI Model Providers (OpenAI, Anthropic, Google) | Dependent supplier; est 20-40% of COGS; OpenAI owns Windsurf (conflict of interest) | OpenAI: est $3B+ ARR; Anthropic: est $1B+ ARR; per-token pricing with rising leverage | Winner: upstream margin capture as downstream coding environments commoditize |
| Cloud Compute (AWS, Azure, GCP) | Infrastructure dependency | AWS: $100B+ revenue; GPU demand rising with AI inference workloads | Winner: AI inference demand growing faster than supply |

Cursor sits today as a **Focused Application** play: best-in-class developer experience with whole-codebase context and agent-mode multi-file editing. It is not yet a System of Record. GitHub owns the authoritative codebase history and commit record. The path to **System of Record** status requires persistent org-specific indexing, currently unbuilt per the Gap Analysis.

**Code Cost Curve Impact**

The Code Cost Curve describes the cost to produce equivalent code output halving approximately every 12 months, driven by GenAI coding tools ([When Code Gets Cheap: What Comes After SaaS?](https://www.linkedin.com/pulse/when-code-gets-cheap-what-comes-after-saas-sean-o-neill-kfsve/)).

**What gets cheaper:** Basic code generation (boilerplate, tests, documentation, routine feature scaffolding) is approaching near-zero marginal cost. Line-completion, Copilot's core feature, is effectively commoditized within 12 months. Any Cursor capability replicable via a direct model API call loses pricing power as OpenAI, Anthropic, and Google invest in developer-facing surfaces.

**What gets more valuable:** Persistent organizational codebase context (proprietary; not replicable by hyperscalers without the same dataset), cross-customer DORA velocity benchmarks (requires 18+ months of enterprise cohort data to build), private VPC deployment (regulated enterprise unlock Tabnine already holds), and trust infrastructure (SOC 2, signed DPA, audit logs). These assets compound with usage and time; raw model capability does not.

**Timeline:** At 12 months, Copilot bundling at near-zero M365 marginal cost weakens Cursor's proposition among cost-sensitive buyers. At 24 months, without stateful org indexing in production, switching cost approaches zero and Copilot renewals beat Cursor on price with comparable feature parity. The 18-month architectural gate from the Gap Analysis is confirmed here as structural, not aspirational.

**Winners and Losers (1-3 Year Horizon)**

**Winners:** Foundation model providers (OpenAI, Anthropic, Google) capture upstream margin as coding environments commoditize. Cloud infrastructure (AWS, Azure, GCP) wins on inference demand rising faster than supply. Enterprise buyers gain most: more code shipped per headcount dollar. Companies with proprietary codebase data assets or compliance moats (Tabnine's on-prem position) hold pricing power.

**Losers:** Commodity code completion tools without hyperscaler distribution. Offshore development outsourcers: hourly-rate arbitrage is structurally undermined by 10x productivity multipliers. Junior and entry-level developers face near-term wage and employment pressure as routine coding tasks (boilerplate, test generation, documentation) automate at scale. Long-run Jevons demand expansion may absorb displaced workers over five or more years, but near-term displacement is real and should not be softened in workforce planning.

**Cursor today:** Ambiguous, trending toward Loser. Stateless indexing means no switching cost, no data moat, and no structural counterargument to Copilot bundling on price. Cursor becomes a Winner only by closing both architectural gates (stateful indexing, private VPC) within 18 months.

**Jevons Paradox Assessment**

The Jevons Paradox states that as technological progress increases the efficiency of resource use, total consumption of that resource tends to rise rather than fall ([Jevons paradox, Wikipedia](https://en.wikipedia.org/wiki/Jevons_paradox)).

As AI coding cheapens, total software output will expand: more features per engineer, more internal tooling, more companies able to build software products. Total demand for coding environments likely rises 3-5x over five years. The question is whether Cursor captures that surplus (essential infrastructure, high switching cost, hard to substitute) or faces pricing collapse (interchangeable tool, zero switching cost, margin competed away).

Today, Cursor sits closer to commodity pressure. Stateless sessions mean any equivalent tool is a zero-cost switch. Hyperscalers hold distribution advantages Cursor cannot match at current architecture.

What shifts Cursor toward surplus capture: persistent org codebase indexing (switching cost that compounds with each session), a cross-customer DORA dataset (benchmark data no individual enterprise can replicate alone), and private VPC deployment (compliance moat no hyperscaler matches for regulated industries). Each converts Cursor from a better tool into organizational infrastructure: the procurement classification enabling 20-30x ARR exit multiples rather than tool-tier 8-12x.

Without those moats, the Jevons Paradox works against Cursor. Rising demand attracts more competitors, compresses pricing, and widens the gap between the current $9B valuation and a defensible terminal value.

**Sources**

Value Stack and Code Cost Curve framework:
- [When Code Gets Cheap, What Comes After SaaS?](https://www.linkedin.com/pulse/when-code-gets-cheap-what-comes-after-saas-sean-o-neill-kfsve/) - Code Cost Curve definition, value stack layer analysis, surplus capture vs. commodity pressure framing

Jevons Paradox:
- [Jevons paradox, Wikipedia](https://en.wikipedia.org/wiki/Jevons_paradox) - economic principle definition and spectrum framing

Competitor revenue benchmarks (approximate; from public reporting and industry estimates):
- [GitHub Copilot](https://github.com/features/copilot) - pricing tiers; ARR est from analyst estimates and Microsoft investor disclosures
- [Atlassian Investor Relations](https://investors.atlassian.com) - public revenue, FY2024
- OpenAI and Anthropic ARR estimates from Bloomberg and The Information, 2024-2025 (paywalled)

Prior modules consumed: Gap Analysis, Competitive Landscape, ICP, JTBD, Positioning, Future Press Release
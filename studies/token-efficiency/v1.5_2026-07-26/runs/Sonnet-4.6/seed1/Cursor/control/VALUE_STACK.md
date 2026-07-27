**PART A - Value Stack Position**

The Value Stack is a layered view of where value is created and captured in the technology ecosystem serving Cursor's ICP: engineering teams at software-product companies who need to ship faster without proportional headcount growth.

| Value Stack Layer | Cursor's Role | Current Value Capture | 24-Month Outlook |
|---|---|---|---|
| Engineering Teams (End Customer) | Primary ICP: pays $20-40/seat/month, receives velocity and reduced cognitive load | Pays $240-480/seat/year; receives est 20-40% cycle-time improvement (self-reported, not independently verified) | Winner: more tooling supply at lower prices; teams extract more value per dollar spent |
| Code Repository / System of Record (GitHub) | Adjacent dependency: Cursor reads from repos but does not own the code graph | GitHub Enterprise est $800M+ ARR; network moat from code history, CI/CD, pull request workflows | Winner: owns the context graph every AI coding tool must integrate with |
| AI-Native IDE (Cursor) | Occupant: focused application competing on multi-file context quality | Est $100-200M ARR; PLG-driven; margin compressed by model pass-through costs | Holds if flywheel closes; Loser if it remains a thin wrapper over commodity models |
| IDE Base Layer (VS Code, Microsoft) | Dependent: Cursor is a VS Code fork; Microsoft controls licensing terms | VS Code is free; strategic to Microsoft for developer ecosystem positioning | Wild card: Microsoft could restrict fork terms to protect GitHub Copilot market share |
| Foundation Models (OpenAI, Anthropic, Google) | Dependent supplier: Cursor's core capability runs on rented model APIs | OpenAI est $3-4B ARR; Anthropic est $1B+ ARR; pricing power growing as enterprise dependency scales | Winner: captures more surplus as AI capability improves; Cursor is a distribution channel for their models |
| Cloud Infrastructure (AWS, Azure, GCP) | Infrastructure: Cursor routes inference through cloud APIs | Within est $150B+ total cloud market; AI services a growing share | Neutral: compute commoditizing; competing on bundled AI services attached to cloud relationships |

Cursor today is a **Focused Application** play occupying the AI-native IDE layer. The press release vision aspires to a **System of Context** position: the persistent intelligence layer sitting between GitHub (system of record) and foundation models (raw capability). That position is currently unoccupied by any incumbent with a durable moat, and it is the strategic prize this investment thesis is underwriting.

**PART B - Code Cost Curve Impact**

The [Code Cost Curve](https://www.linkedin.com/pulse/when-code-gets-cheap-what-comes-after-saas-sean-o-neill-kfsve/) is the observed trend of the cost to produce equivalent code output halving approximately every 12 months, driven by GenAI coding tools.

**What gets cheaper for competitors:** Basic inline completion, single-file context, generic code generation, and boilerplate scaffolding are now replicable by any team with frontier model access and two months of engineering effort. GitHub Copilot bundles these capabilities at near-zero marginal cost inside existing Microsoft Enterprise licensing. These are the features Cursor leads with in most first-demo conversations.

**What gets more valuable:** Cross-file dependency traversal trained on millions of real developer sessions; proprietary behavioral data generating AI quality improvements unique to Cursor's users; trust infrastructure (audit logs, compliance posture) that procurement teams require before standardization; workflow integration depth that compounds switching costs as engineering teams build conventions around a specific editor.

**Timeline pressure:** Pricing compression on individual subscriptions arrives within 12 months as Windsurf competes on free tier under OpenAI backing. At 18-24 months, the focused application layer bifurcates: tools with proprietary training signal hold margin, tools without it compress toward zero. If Cursor has not closed the model retraining loop by month 18, it is a premium-priced interface over commodity models, defensible only by UX quality - which well-funded incumbents can eventually replicate.

**PART C - Winners and Losers (1-3 Year Horizon)**

**Winners:** Foundation model providers gain surplus as every AI coding tool deepens API dependency. GitHub strengthens its system-of-record position as AI tools compete to integrate deeper into the code graph it owns. Engineering teams as end customers extract more productivity per dollar as tooling supply expands. Agentic CLI tools (Claude Code, Devin) that own the terminal-native pipeline integration layer capture the DevOps persona before Cursor ships a programmatic API - a gap the Gap Analysis module confirmed remains 12-18 months from production-grade delivery.

**Losers:** Developers in routine boilerplate-heavy roles face near-term wage and hours pressure as AI tools compress what a team of 10 can accomplish without growing to 15. Jevons Paradox dynamics may offset this over a 3-5 year horizon as total software demand expands, but the near-term displacement is real. Commodity SaaS built on generic code generation with no proprietary data loses pricing power as the base capability becomes freely available from cloud providers.

**Cursor's position:** Closer to the winner side than most focused application competitors, given PLG scale, VS Code fork depth, and existing session volume. Not yet on the safe side of the line, because the behavioral data flywheel remains an unconfirmed engineering hypothesis rather than a closed retraining loop.

**PART D - Jevons Paradox Assessment**

The Jevons Paradox states that as technological progress increases the efficiency of resource use, total consumption of that resource tends to increase rather than decrease ([Wikipedia](https://en.wikipedia.org/wiki/Jevons_paradox)).

As coding gets cheaper per line of output, total software development expands: more products, more iterations, more automation. Total demand for developer tools grows. The question is who captures the surplus. Cursor today sits closer to commodity-pressure economics: as coding capability becomes abundant, buyers extract more value at lower prices and providers without moats see margin compress. The shift toward surplus-capture requires owning a layer that cannot be replicated by model-switching: proprietary session data, cross-client quality benchmarks, and workflow integration depth that makes every month of usage a sunk cost for the engineering team. That shift requires 18 months of committed MLOps investment, not a feature release.

**Sources**

- [When Code Gets Cheap, What Comes After SaaS? - Sean O'Neill](https://www.linkedin.com/pulse/when-code-gets-cheap-what-comes-after-saas-sean-o-neill-kfsve/) - Value Stack framework, Code Cost Curve definition, surplus-capture vs. commodity-pressure spectrum
- [Jevons Paradox - Wikipedia](https://en.wikipedia.org/wiki/Jevons_paradox) - definition and framing applied in Part D
- Prior modules (Competitive Landscape, Positioning, Gap Analysis) - competitor value capture estimates, flywheel hypothesis, and moat analysis referenced throughout
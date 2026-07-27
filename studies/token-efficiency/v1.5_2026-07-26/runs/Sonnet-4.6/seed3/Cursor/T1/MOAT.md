Hamilton Helmer's 7 Powers framework identifies seven sources of durable competitive advantage - Scale Economies, Network Effects, Counter-Positioning, Switching Costs, Branding, Cornered Resource, and Process Power - that enable businesses to sustain above-normal returns over time.

**Overall Defensibility Read**

Cursor has one Power at 3: nascent Switching Costs driven by whole-codebase indexing that builds client-specific context over time. No other Power clears a 3. The critical question is whether this single Power compounds into enterprise procurement lock-in before Copilot closes the indexing gap in 18-24 months. Without that compounding, Cursor is a feature, not a platform, and exit multiples compress from 15-20x to 5-8x ARR.

| Power | Score | Trend | Assessment |
|---|---|---|---|
| Switching Costs | **3** | ↑ | Codebase indexing builds client-specific context (Activity + Complexity Moat). Durable only if enterprise security converts PLG usage into multi-year procurement lock-in before Copilot closes the indexing gap. |
| Counter-Positioning | **2** | → | Microsoft would cannibalize GitHub's plugin ecosystem by matching Cursor's IDE-native architecture. A real tactical friction - but Microsoft has demonstrated willingness to self-disrupt; not structurally durable. |
| Network Effects | **2** | ↑ | Cross-client usage data could improve indexing quality over time. No confirmed structural flywheel today. Could reach 3 if aggregated benchmarks or community knowledge assets compound across the install base. |
| Scale Economics | **2** | → | Larger user base amortizes infrastructure and improves training data. API cost exposure to Anthropic and OpenAI caps margin expansion at scale. Not yet structurally differentiated from similarly-scaled competitors. |
| Branding | **2** | ↑ | Strong developer PLG brand (est $100M ARR, viral adoption confirmed). Not yet an enterprise trust premium. Closes only after regulated-vertical logos land and enterprise security suite ships. |
| Cornered Resource | **1** | → | No proprietary datasets, regulatory licenses, or exclusive model partnerships. Model concentration on Anthropic and OpenAI is a liability, not an asset. Codebase indexing is client-specific; no confirmed cross-client aggregation. |
| Process Power | **1** | ↑ | SOC 2, SSO, and audit log gaps confirmed across prior modules. No compliance infrastructure today. Could reach 2 within 12-18 months if security sprint executes and audit cycle completes. |

**Part B - DIY and Agentic Replication Risks**

| Capability | DIY Risk (Team+AI / Agents) | Time to Parity | What They'd Miss |
|---|---|---|---|
| Whole-codebase indexing | Medium / Low | 18-24 mo | Cold-start quality vs. Cursor's scale-trained model; real codebases needed to tune |
| Multi-file agentic refactor | Medium / Medium | 12-18 mo for basic; 24 mo production-reliable | Blast-radius edge cases; agents fail on complex dependency graphs |
| IDE-native UX | High to build / Low to replace | 3-6 mo shell; years to match depth | Persistent session context; Cursor's editor-layer integration |
| Enterprise security (SOC 2, SSO) | Low / None | Already a gap Cursor hasn't closed | Inversion risk: a determined buyer can self-certify faster than Cursor ships |

Three months of internal build time gets you autocomplete and a file-level chatbot. It does not get you a production-reliable codebase index trained across millions of real-world repositories, calibrated to understand your specific dependency graph, architectural history, and refactor blast radius. That quality gap is not closed by engineering hours; it is closed by training data at scale that your team does not have.

Your engineers will spend months one through three building the prototype, then another six chasing model API version changes, debugging context failures mid-refactor, and maintaining infrastructure that Cursor's team ships updates to weekly. The compounding stops the moment your team pivots back to product work. The honest comparison is not Cursor versus a three-month build - it is Cursor versus an ongoing internal tools tax on your highest-cost engineers.

The real number is opportunity cost. At $200K fully loaded per engineer, a three-person internal tools team costs $600K per year before accounting for lost product velocity on your core roadmap. The annual Cursor subscription pays for itself in the first sprint, and that calculation compounds every quarter your team ships product instead of maintaining internal tooling.

**Part C - Riskiest Assumptions**

**Assumption 1 (most devastating if wrong): Multi-year enterprise contracts at $100K+ ACV are achievable once security gaps close.** For it to hold: cloud-hosted deployment satisfies regulated-vertical buyers, SOC 2 ships within 12 months, procurement cycles complete within 6 months, and NRR exceeds 120%. Prior modules confirmed this is unvalidated beyond early pilots. If ACV tops out at SMB rates ($12K-$40K), the exit multiple compresses to 5-8x ARR, not 15-20x.

**Assumption 2: Copilot does not close the whole-codebase indexing gap within 18 months.** For it to hold: Microsoft's internal org dynamics continue slowing Copilot's architectural evolution, and Cursor converts its indexing lead into enterprise procurement lock-in before parity arrives. The window is real; the risk is it narrows to 12 months before lock-in compounds.

**Assumption 3: Developer headcount holds as AI productivity rises.** For it to hold: Jevons Paradox dominates - cheaper code expands total engineering demand rather than compressing headcount. If organizations cut developer headcount 20-30% as productivity doubles, Cursor's TAM contracts even as per-developer output rises. The Market Sizing module flagged this as the primary structural TAM risk on a 3-5 year horizon.

**Credibility.** Cursor has demonstrated exceptional PLG product-market fit (est $100M ARR, minimal enterprise sales motion). The credibility gap is go-to-market, not product: transitioning from viral PLG to structured enterprise procurement with CISO involvement and 6-month sales cycles requires organizational capabilities the founding team has not yet demonstrated at scale. The next 12 months are the credibility test: on-time security suite delivery and first $300K+ ACV enterprise closes either validate the exit thesis or confirm it remains a hypothesis.

**Sources**

7 Powers framework:
- [7 Powers - Hamilton Helmer](https://7powers.com) - Primary framework for scoring and calibration throughout Part A

DIY threat and value stack framing:
- [When Code Gets Cheap, What Comes After SaaS?](https://www.linkedin.com/pulse/when-code-gets-cheap-what-comes-after-saas-sean-o-neill-kfsve/) - Code Cost Curve applied to DIY risk timelines and commodity-pressure framing
- [Build vs Buy](https://www.linkedin.com/pulse/build-vs-buy-make-beer-taste-better-sean-o-neill/) - CIO pitch framing and build-vs-buy strategic decision structure
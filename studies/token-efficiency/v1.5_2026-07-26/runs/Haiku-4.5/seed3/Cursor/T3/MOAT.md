Helmer's 7 Powers framework is a strategic model identifying the seven sources of durable competitive advantage that enable businesses to sustain above-normal returns over time (see [7 Powers](https://7powers.com/)).

**Overall defensibility read:** Cursor has zero Powers scoring at 4 or above and likely one Power at 3 (Switching Costs, possibly Branding). This is structurally weak defensibility. The company depends entirely on securing exclusive model partnerships (load-bearing by EOY 2025), validating velocity persistence beyond 90 days, and executing enterprise compliance faster than competitors can. Without these external wins, Cursor becomes a commodity UI on commodity APIs by 2027-2028, and the 18-month execution window becomes untenable.

**PART A - Helmer's 7 Powers Assessment**

| Power | Score (1-5) | Trend | Assessment |
|---|---|---|---|
| **Cornered Resource** | **2** | ↑ if partnerships ship; ↓ if not | Cursor could own exclusive model partnerships (cost, latency, agentic APIs), but no deal confirmed. Proprietary codebase data and user behavior data exist but are not defensible—competitors collecting similar signals. This Power jumps to 4 IF exclusivity closes by EOY 2025; otherwise remains commodity. Evidence: Value Stack module flags "exclusive partnerships required by EOY 2025" as load-bearing. |
| **Switching Costs** | **2** | ↓ | 30-minute onboarding from VS Code reduces switching friction. Main lock-in is user habit, not data or architecture. Code Cost Curve halving every 12 months erodes IDE choice friction—agents will commoditize editor selection within 24 months. Trend weakens as incumbents match UX parity and model providers launch native IDEs. Evidence: Positioning module predicts VS Code parity in 18-24 months. |
| **Branding** | **2** | → | Cursor has strong brand within developer communities but zero pricing power. Developers choose based on velocity/cost, not brand trust. Enterprise branding is absent (no Fortune 500 case studies, no compliance reputation). Freemium + $20/mo pricing indicates brand commands minimal premium. Trend stable but weak: brand is valuable for user acquisition, not for defensibility. Evidence: ICP module shows Cursor resonates with CTO/Senior Engineer (bottom-up), not Enterprise VP (top-down). |
| **Scale Economics** | **2** | ↓ | Model API costs collapse with volume discounts, but code generation is commoditizing. Infrastructure economies flatten as cloud services standardize. Per-unit cost advantage erodes within 12 months as competitors achieve similar scale. No proprietary cost structure evident. Evidence: Code Cost Curve compression and DIY threat assessment show commoditization accelerating. Trend weakens as model inference margins compress. |
| **Counter-Positioning** | **1** | → | No business model incompatibility. VS Code (free) could adopt Cursor's UX without revenue cannibalization. JetBrains ($250-700/yr) has no reason to resist "AI-native architecture" positioning—it's a feature descriptor, not a strategic moat. Incumbents face zero constraint in replicating this architecture. Evidence: Competitive Landscape module shows VS Code/JetBrains can achieve parity in 18-24 months without strategic conflict. |
| **Network Effects** | **1** | → | No cross-client data effects (each codebase is proprietary). No marketplace dynamics (tool, not platform). Community effects (plugins, themes) are weak. Product does not become more valuable to any customer as more developers use it. Evidence: Value Stack and JTBD modules show zero network mechanics. Trend stable at 1 (absent). |
| **Process Power** | **1** | ↓ | UX polish and fast iteration are replicable in 12-18 months. Enterprise compliance process (SSO, audit, FedRAMP) is unshipped—competitors can match via acquisition or in-house build. No operational moat evident. Evidence: Gap Analysis flags "enterprise compliance unshipped Q1 2026." Trend weakens as Windsurf/Codeium and incumbents invest in product maturity. |

**PART B - Replication Risks (DIY and Agentic)**

| Capability | DIY Risk (Team+AI / Agents Only) | Time & Quality vs. Cursor | What They'd Miss |
|---|---|---|---|
| Full-codebase indexing | Medium | 2-3 mo; good for monoliths, brittle for polyglot | Hybrid language support, semantic matching |
| Multi-file code generation | High | 1-2 mo; functional for brownfield | Pattern recognition, test accuracy, dependency inference |
| Sub-2-second latency | Low | 4-6 mo self-hosted; commodity cloud 3-5s | Cursor's 3x latency advantage erodes in 12 months |
| Editor integration & streaming | High | 2-3 mo via VS Code plugin framework | UX polish (replicable in 6-9 months) |
| Model selection/routing | High | 1-2 mo; LangChain, LiteLLM available | No proprietary logic defensible |
| Compliance & audit trail | Low | 6-12 mo | Cursor hasn't shipped these either |

**Pitch to skeptical CIO:** Your team can build a functional AI code editor in 2-3 months using Claude API and VS Code plugins. The real cost is 12-18 month refinement to match Cursor's UX, latency, and multi-language support—while your engineers are diverted from shipping product. The harder question: is this actually faster for YOUR codebase and domain? That requires 90+ days of validation, not a 12-week build. Even if you build it, you still own the compliance roadmap, model vendor relationships, and ongoing maintenance. Cursor absorbs that risk for $20/mo in the SMB case. If you're enterprise-scale, the calculus shifts: $500k+ to build + own + maintain your internal tool, or wait for Cursor's enterprise features (SSO, audit shipping Q2 2026) and pay $500k+/yr. The trade-off is not "build vs. buy"—it's "outsource execution risk and focus on your product velocity" vs. "build and maintain another platform."

**PART C - Riskiest Assumptions for Cursor Proposition**

**Assumption 1: 20-30% velocity gains persist beyond 90 days (not a novelty effect).**

What must be true: Sustained improvements in code generation accuracy, latency, and multi-file understanding that compound over time, not decay due to user habituation or model commoditization.

Credibility: MEDIUM-LOW. Validation plan (Discovery module) targets "60%+ of 90d cohort sustain gains; churn <12% at 90–180d," but this is aspirational, not proven. AI-productivity claims often follow novelty curves (spike, then normalize). If this assumption fails, TAM contracts 40-50% and SMB/startup TAM becomes $120-175M instead of $200-350M. Leadership credibility depends on having live customer cohort data showing persistence; this is not yet public.

**Assumption 2: Enterprise prioritizes velocity over governance/compliance (SSO, audit, FedRAMP are secondary).**

What must be true: Enterprise VPs/Directors accept governance gaps to unlock velocity gains—contradicting standard enterprise SaaS priority order (compliance first, features second). Gap Analysis flags this explicitly: "Enterprise governance secondary to velocity (if false: –$100–150M TAM)."

Credibility: LOW. Enterprise decision-makers manage risk exposure, support SLAs, regulatory compliance. The hypothesis that velocity overrides governance is not validated with real enterprise prospects. If this assumption fails, Cursor's enterprise TAM collapses from $150-250M to unachievable; exit multiple compresses from 8-10x to 4-6x. Leadership credibility on this dimension is weak (no named Fortune 500 champions; no published case studies).

**Assumption 3: Exclusive or preferred model partnerships (OpenAI/Anthropic/Google) are defensible and secured by EOY 2025.**

What must be true: Model providers grant Cursor preferential pricing, latency SLAs, agentic API access, or code fine-tuning that competitors cannot access. These partnerships must be exclusive or sufficiently preferred to create a 12-24 month defensibility window.

Credibility: MEDIUM-LOW. Model providers incentivize API volume (maximize usage) over exclusivity (concentrate usage). OpenAI already embedded Copilot in VS Code and GitHub; Anthropic has not launched native IDE; Google abandoned Cloud Shell. Cursor's leverage is modest (1-2M users vs. VS Code 50M+). If partnerships fail or are non-exclusive, Cursor's defensibility collapses to "better UX"—replicable in 18-24 months. Leadership's negotiating position is uncertain; no public evidence of deal progress.

**Credibility of Cursor Leadership to Achieve This Plan:**

Cursor has credible product engineering chops (AI-native IDE is architecturally sound). Execution risk is HIGH due to four sequentially dependent milestones in 18 months, each with external dependencies: velocity validation (market), model partnerships (vendor), enterprise compliance (roadmap delivery), agentic API maturity (product). Success hinges on MODEL PARTNERSHIPS (external dependency outside Cursor's control) and velocity persistence (market-driven, not purely engineering). If either slips 6+ months, competitive window narrows and exit multiple compresses to 4-6x ($600-900M exit) instead of 8-10x ($2.4-3B).

**Sources**

- Helmer's 7 Powers: https://7powers.com
- Positioning Statement (prior module) - Competitive parity timeline, partnership defensibility
- Value Stack (prior module) - Code Cost Curve compression, moat load-bearing dependencies
- Gap Analysis (prior module) - Execution window, critical decisions, effort estimation
- Competitive Landscape (prior module) - VS Code/JetBrains parity timeline, agent threat
- Sean O'Neill, "When Code Gets Cheap, What Comes After SaaS?": https://www.linkedin.com/pulse/when-code-gets-cheap-what-comes-after-saas-sean-o-neill-kfsve/ - Code Cost Curve, moat disruption, defensibility framework
- Sean O'Neill, "Build vs Buy": https://www.linkedin.com/pulse/build-vs-buy-make-beer-taste-better-sean-o-neill/ - DIY threat assessment, build-or-buy logic
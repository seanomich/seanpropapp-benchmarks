**Value Stack Position**

The Value Stack represents the layered ecosystem of companies and services that create and capture value in the software development tools market.

**Current Value Chain Today (Pre-Cursor Scale)**

| Value Stack Layer | Key Players & Est. Annual Value | Cursor's Role | Current Value Capture |
|---|---|---|---|
| End Customer / Engineering Teams | Tech companies of all sizes | Indirect—serves engineers, not directly sold to procurement | est $1-2M (Cursor revenue), est $20-30B industry spend on developer tooling |
| Internal IT / DIY Development | Companies building custom IDE extensions | Substitute threat—team could build Cursor alternative in-house | Zero external spend (internal R&D cost only) |
| Systems Integrators & Implementation | Consulting firms customizing development tools | Minor supplier—some SI firms recommend Cursor | est $500M-1B annually (industry-wide) |
| Vertical SaaS with Moats | Industry-specific dev tools and workflows | Non-competitor—Cursor is horizontal, not vertical | est $2-5B annually |
| System of Record / System of Context | GitHub, GitLab, Jira (code, project management) | Integrated customer—Cursor pulls code context from these | est $20-30B annually (Microsoft, Atlassian revenue from dev tools) |
| **Focused Applications (AI-Native Coding)** | **Cursor, Copilot, JetBrains AI, Codeium** | **Cursor's current position—direct competition** | **est $2-5B category; Cursor est $20-50M ARR (small share)** |
| Commodity Application SaaS | CI/CD platforms, notification services | Complementary—Cursor integrates with, does not substitute | est $5-10B annually |
| Horizontal Platforms (APIs, Infrastructure) | Model APIs (OpenAI, Anthropic), cloud providers (AWS, Azure, GCP) | Direct dependency—Cursor resells Claude/GPT-4 inference | est $50-100B+ annually (cloud + model API revenue pools) |
| Foundation Models | Claude, GPT-4, Gemini | Value supplier—Cursor relies on inference quality | est $10-50B potential market (model providers' upside) |
| Cloud Infrastructure | Compute and storage | Transparent cost—Cursor's margin depends on inference cost management | tens of billions annually |

Cursor's position is Focused Application (IDE-tier). Unlike System of Record players (GitHub, Jira) that own workflow data and developer context, Cursor owns the interface but depends on third-party models and version control integration. Cursor's defensibility is high only if: (1) multi-file context speed advantage persists (18-24 months window), (2) organizational switching costs rise faster than competitors can replicate (team features, compliance), or (3) proprietary codebase indexing creates durable advantage. If none of these materialize, Cursor remains a replaceable layer subject to commodity pressure from above (model providers controlling costs) and below (Copilot optimizing speed within VS Code).

---

**Code Cost Curve Impact on AI-Native Coding Defensibility**

The Code Cost Curve is the observed trend that the cost to produce equivalent code output halves approximately every 12 months, driven by GenAI coding tools. Reference: [When Code Gets Cheap: What Comes After SaaS?](https://www.linkedin.com/pulse/when-code-gets-cheap-what-comes-after-saas-sean-o-neill-kfsve/)

**What gets cheaper as the curve compresses:**

- **Multi-file refactoring capability**: Today, Cursor's primary differentiation is fast, context-aware refactoring across files. As Claude and GPT-4 improve at codebase reasoning, this becomes cheaper to replicate. Competitors (Copilot, JetBrains, or a startup fork) can integrate equivalent functionality with declining effort. Replication cost: 4-6 weeks with 2-3 engineers by 2028.

- **Custom IDE builds**: The cost of forking VS Code, integrating a model API, and shipping a functional IDE collapses. A well-resourced startup can build Cursor-equivalent product in 12-18 months rather than 3-4 years. Barrier to entry erodes dramatically.

- **Fine-tuned models for teams**: As model fine-tuning becomes cheaper, teams can train specialized models on their codebase rather than relying on general-purpose Claude/GPT-4. Cursor loses vendor lock-in advantage.

**What gets MORE valuable as code costs collapse:**

- **Team lock-in and organizational switching costs**: Speed advantage is temporary. But if Cursor owns team workflows (integrations with Jira, GitHub, CI/CD, tests, code review), switching cost rises despite feature parity. This is durable defensibility.

- **Trust and code quality guarantees**: As code generation commoditizes, trust becomes scarce. Cursor that guarantees consistent output, adherence to team standards, and auditability becomes premium. Quality moats replace speed moats.

- **Proprietary codebase data and architectural intelligence**: Cursor's index of your code, patterns, and conventions is proprietary and non-transferable. This becomes MORE valuable as models commoditize, enabling personalization competitors cannot match without months of re-indexing.

- **Compliance and governance infrastructure**: As development accelerates, regulatory oversight becomes MORE critical. SOC 2, HIPAA, audit trails, code-provenance tracking shift from nice-to-have to required. Cursor that owns this layer captures premium pricing.

**Timeline pressure:**

Cursor's speed advantage faces commoditization by Q4 2027-Q2 2028 (18-24 months). By then, Copilot inference improves 40-60%, GitHub adds native multi-file refactoring to VS Code, and open-source alternatives (fine-tuned Llama, Ollama) become viable. Cursor MUST build organizational lock-in (team admin, compliance certifications, integrations ecosystem) by Q2 2027, before speed advantage erodes. Missing this window relegates Cursor to individual preference (no budget authority) with 70%+ lower valuation potential.

---

**Winners and Losers (1-3 Year Horizon)**

**Winners (capturing surplus as code gets cheap):**

Foundation model providers (OpenAI, Anthropic, Google) own inference infrastructure; pricing power holds or increases. GitHub/Microsoft (Copilot bundled with VS Code and enterprise GitHub) leverage distribution and org lock-in. DevOps and compliance platforms capture growing governance TAM as code accelerates.

**Losers (value proposition erodes):**

Consulting and implementation services (cost-per-project collapses 20-30% as code generation improves). Implementation partners without product wrap face margin compression. Cursor (if org lock-in fails): without team adoption and switching costs, Cursor becomes fast-but-fragile, valued at $200-500M rather than $2-3B.

Cursor currently benefits from early adopter momentum and genuine speed advantage. But on an 18-24 month horizon, Cursor shifts to loser category unless team adoption, compliance infrastructure, and integrations ecosystem are operational by mid-2027.

---

**Jevons Paradox Assessment**

The Jevons Paradox states that as technological progress increases the efficiency of resource use, total consumption of that resource tends to increase rather than decrease. Applied to code generation: cheaper code expands total software output, but surplus distribution depends on market structure.

Cursor sits on a spectrum between surplus capture (foundry model: high switching cost, pricing power persists) and commodity pressure (IDE commodity: pricing collapses as competitors enter, all surplus flows upstream to models). Cursor must shift toward surplus capture by owning organization-level switching costs (team governance, compliance, integrations) and proprietary codebase data. Without these, Cursor is commodity pressure: replaceable, margin-compressed, dependent on model provider pricing.

---

**Sources**

- Sean O'Neill, "When Code Gets Cheap, What Comes After SaaS?": https://www.linkedin.com/pulse/when-code-gets-cheap-what-comes-after-saas-sean-o-neill-kfsve/ (Code Cost Curve, Value Stack, moat erosion framework)
- Sean O'Neill, "Build vs Buy": https://www.linkedin.com/pulse/build-vs-buy-make-beer-taste-better-sean-o-neill/ (DIY competitive threat assessment)
- Competitive Landscape Module (prior): Copilot feature parity timeline, 18-24 month commoditization window
- Ideal Customer Profile & JTBD Modules (prior): team adoption and organizational switching drivers
- Jevons Paradox on Wikipedia: https://en.wikipedia.org/wiki/Jevons_paradox
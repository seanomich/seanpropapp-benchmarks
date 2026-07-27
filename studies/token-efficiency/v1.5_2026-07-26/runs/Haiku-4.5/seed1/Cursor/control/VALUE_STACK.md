The Value Stack represents the layered ecosystem where value is created and captured—from end users to infrastructure—in the market for code editors and AI-assisted development tools serving Cursor's ICP.

**Current Value Capture Before AI-Native IDE Scale**

| Layer | Current Players | Annual Value Capture | Role in Ecosystem |
|---|---|---|---|
| End Developer / Team | Individual developers, engineering teams 5–250 | $2.3B TAM; est $20–1000/year per developer | Buyer of IDE and AI tools; receives 10–20% code velocity gains |
| IDE Platform / Distribution | VSCode (GitHub), JetBrains, Visual Studio | VSCode: free + GitHub integration (enterprise SaaS bundle); JetBrains: est $500M+ ARR; VS: bundled in Microsoft Enterprise | Provides editor infrastructure, cloud integration, enterprise SSO, distribution reach |
| AI Coding Assistant | GitHub Copilot, Cursor, JetBrains AI Assistant | Copilot: est $2–3B annualized (embedded in GitHub Enterprise + 10M free users); Cursor: $15–30M ARR; JetBrains AI: $50–100M ARR bundled | Layers AI capabilities onto IDEs; Cursor captures 1–2% of AI assistant TAM today |
| Foundation Models | OpenAI (GPT), Anthropic (Claude), open-source (Llama, Mistral) | OpenAI: $80B+ valuation; Anthropic: $5–20B valuation; open-source: zero direct revenue | Provides underlying LLM capability; drives pricing power in AI layer |
| Model API Pricing Layer | OpenAI API, Anthropic API, cloud model endpoints | $1–2B annual spend across all model providers | Monetizes foundation models; OpenAI and Anthropic are margin-positive at scale |
| System of Record | GitHub (workflow, repos, enterprise agreements, SSO) | Bundled into Microsoft enterprise; GitHub Enterprise est $1B+ annual revenue component | Controls developer workflow, code ownership, enterprise integration; highest defensibility |

**Cursor's Current Position:** Focused application layer, dependent on VSCode distribution and third-party model APIs (Claude, GPT). Captures value through subscription ($20–1000/year per user) but has no defensible System of Record position and weak enterprise distribution.

**24-Month Outlook (Winner/Loser/Holds)**

GitHub/Microsoft: Winner—System of Record + enterprise distribution + Copilot integration tightens grip. Holds pricing power.

Anthropic: Conditional winner—If negotiates exclusive or preferred IDE partnerships, Claude becomes default model in major tools. Otherwise, commoditized as one of many models.

JetBrains: Holds or slight winner—Multi-model support baked into IDEs; loyal installed base; slower execution risk than VSCode ecosystem.

Cursor: Loser on current trajectory—Speed advantage erodes within 12–18 months as Copilot executes. Without team/enterprise moats, revenue plateaus at $50–75M. Positioning becomes niche (model flexibility for 5–10% TAM) by 2028.

Open-source LLMs: Winner—Cost curve commoditizes local inference; DIY coding tool alternatives become viable; Ollama + CLI + GitHub Actions replaces Cursor for budget-conscious teams.

---

**The Code Cost Curve and Its Impact**

As the cost to produce equivalent code output halves approximately every 12 months (driven by GenAI coding tools), three dynamics reshape Cursor's defensibility: [When Code Gets Cheap: What Comes After SaaS?](https://www.linkedin.com/pulse/when-code-gets-cheap-what-comes-after-saas-sean-o-neill-kfsve/)

**What gets cheaper for competitors:**
Multi-model IDE parity (formerly $200K build, 6 months; now $50K, 3 months). GitHub Copilot's latency improvements become cheaper to ship; Cursor's speed advantage erodes faster than execution cycles. DIY infrastructure: teams build VSCode + local Llama + GitHub Actions for $10–20K in engineering time, achieving 70–80% of Cursor's utility. This undercuts Cursor's $20/month individual pricing.

**What gets MORE valuable:**
Developer workflow integration (System of Record). GitHub's position strengthens because switching away from repos, Enterprise SSO, and CI/CD integration becomes expensive, not because Copilot is technically superior. Team/organizational switching costs (audit logs, governance, model policies baked into workflow). Model flexibility *as a brand position*, not a feature—if Anthropic or Cursor positions itself as "the vendor-neutral IDE," it captures developers and CTOs worried about model lock-in. This positioning is defensible only if Cursor owns model orchestration at enterprise scale.

**Timeline pressure:**
12 months: Copilot's UX parity becomes an engineering problem, not a strategic one. Free tier remains feasible. Cursor's speed advantage narrows from "material" to "marginal."

18–24 months: Multi-model support is table-stakes across all major IDEs. Cursor's differentiation shifts from "10x faster" to "model flexibility." Pricing pressure accelerates.

24–36 months: If Cursor hasn't built enterprise moats (API/CLI, team collaboration, governance, ecosystem), revenue growth stalls at $50–75M. Without defensibility, valuation multiple contracts from 5–8x revenue (current venture benchmark) to 3–4x (commodity SaaS). Exit value collapses from $250M–$1B to $150–300M.

---

**Winners and Losers (1–3 Year Horizon)**

Winners capture surplus: GitHub/Microsoft (enterprise distribution, System of Record), Anthropic (if it secures exclusive IDE partnerships), open-source ecosystems (cost curve makes local LLMs viable for teams).

Losers face commodity pressure: Cursor (if speed is the only defensibility), independent IDE vendors, junior developers whose entry-level work becomes agentic scaffolding (12–24 month displacement risk).

Cursor's path to winner status: Negotiate exclusive Anthropic partnership. Ship production-ready API/CLI by Q4 2026. Build team collaboration and governance features by Q2 2027. Transform from "speed tool" to "vendor-neutral development platform." Probability of success: 30–40% (requires flawless execution and Anthropic alignment).

---

**Jevons Paradox: Surplus Capture vs. Commodity Pressure**

The Jevons Paradox states that as a resource becomes cheaper, total consumption increases—but not all producers capture the surplus. [Jevons Paradox](https://en.wikipedia.org/wiki/Jevons_paradox)

Cursor sits on a spectrum. **Surplus capture scenario:** Cursor becomes the orchestration layer for multi-model development at enterprise scale. Pricing power holds. Revenue grows to $500M+. Probability: 30% (requires partnership + enterprise builds).

**Commodity pressure scenario:** Coding tools become interchangeable. Copilot's GitHub integration dominates. Cursor competes on marginal feature differentiation. Pricing pressure drives ARPU toward $10–15/month (50% decline). Revenue growth stalls. Probability: 60% (extrapolates current trajectory).

To shift toward surplus capture, Cursor must: (1) Negotiate exclusive Anthropic partnership making Claude the native model in Cursor. (2) Build API/CLI enabling enterprise orchestration and CI/CD integration. (3) Create ecosystem of integrations and plugins that increase switching costs. (4) Establish governance and compliance layer that makes Cursor the "trusted development platform" for regulated industries.

Without these moves, expect commodity pressure dominance by 2028, with Cursor as a 15–20% niche player ($50–100M ARR plateau) rather than a category leader.

---

**Sources**

- When Code Gets Cheap, What Comes After SaaS?: https://www.linkedin.com/pulse/when-code-gets-cheap-what-comes-after-saas-sean-o-neill-kfsve/
- Jevons Paradox: https://en.wikipedia.org/wiki/Jevons_paradox
- Competitive Landscape Assessment (prior module): Copilot parity risk, GitHub distribution advantage, DIY threat timeline
- Ideal Customer Profile & Jobs To Be Done (prior modules): Developer personas, willingness-to-pay, team purchasing drivers
The Value Stack is a layered view of where value is created and captured across the technology ecosystem serving enterprises building and deploying software. It maps from end-customer needs down through infrastructure, identifying which layers see pricing power expand and which collapse as input costs (like code) fall.

**CURRENT VALUE STACK: ENTERPRISE SOFTWARE DEVELOPMENT (Today)**

| Value Stack Layer | Key Players | Current Value Capture | Cursor's Position |
|---|---|---|---|
| End Customer (Enterprise) | Fortune 500, mid-market, startups | Pays $500–$2,000 per developer annually for tooling | Indirect; captured via seat volume |
| Internal IT / DIY Builds | Enterprise engineering teams | $0 direct cost but $150K–$300K build/maintenance cost per team | Displacement target |
| Systems Integrators / Professional Services | Accenture, Deloitte, consulting arms | $50–100M annually (staffing projects) | Low threat; Cursor complements rather than displaces |
| Vertical SaaS with Real Moats | Salesforce, SAP, industry-specific platforms | $10–20B annually (enterprise vertical software) | Not a threat; orthogonal |
| System of Context (AI-augmented development) | Cursor, Copilot, JetBrains AI, Continue.dev | $500M–$2B emerging; Cursor ~$10–30M today (est.) | **Direct competitor layer** |
| Focused Applications (IDE extensions, agents) | Codeium, Replit Agent, Devin, OpenAI Operator | $50–200M emerging; Devin not yet revenue | Agentic threat emerging |
| Commodity Application SaaS | Office 365, Slack, monitoring dashboards | $50B+ globally | Complementary; not competitive |
| Foundation Models (API-first) | OpenAI (GPT), Anthropic (Claude), Meta (Llama) | $500M–$2B+ annually; pricing pressure beginning | **Cursor's single largest dependency** |
| Cloud Infrastructure (compute, storage) | AWS, Azure, GCP | $50B+ annually | Cursor's fixed cost |

**Cursor sits in the "System of Context" layer, a nascent and contested space.** Unlike vertical SaaS (sticky, defensible) or foundation models (margin-rich, consolidating), Cursor is a thin application layer competing with direct substitutes (Copilot, JetBrains) and facing displacement pressure from above (agentic tools like Devin) and below (as code cost itself collapses). The layer is valuable but not yet stable.

**PART B: CODE COST CURVE IMPACT**

The Code Cost Curve represents the observed trend that the cost to produce equivalent code output halves approximately every 12 months, driven by GenAI coding tools. As this curve compresses, competitive dynamics within the software stack reorganize rapidly.

**What gets cheaper for Cursor's competitors and prospects:**

1. **Boilerplate and routine coding** (12–18 months): Basic CRUD scaffolding, test harnesses, simple refactoring. Internal teams can now replicate 70–80% of Cursor's value proposition for $150K–$300K and in-house labor, eliminating the $20–35/seat/month subscription.

2. **IDE-native code completion** (18–24 months): As foundation models improve and open-source alternatives mature (Llama, Mistral), building a competitive code-completion IDE becomes a 6–8 week engineering effort instead of 6 months. Competitors multiply; pricing pressure accelerates.

3. **Agentic task automation** (24–36 months): Agents like Devin and Claude's code execution capabilities will commoditize 60–80% of maintenance work (refactoring, test rewrites, boilerplate generation, legacy migration). Individual coding productivity gains plateau.

**What gets MORE valuable (and harder to replicate):**

1. **Team governance and audit trails**: As code gets cheaper and faster, governance becomes the bottleneck. Audit logs, RBAC, compliance dashboards, and data residency guarantees cannot be DIY-built cheaply. This layer creates switching costs and defensibility.

2. **Reasoning for architectural and complex cross-service logic**: As agents handle routine tasks, human developers shift toward judgment calls on system design, trade-offs, and risk. Cursor's edge in multi-file semantic understanding becomes more valuable, not less—if positioned correctly as a reasoning tool for seniors, not a code-generation shortcut.

3. **Proprietary training data and fine-tuning**: Cursor's advantage lies not in generic code generation but in understanding the specific customer's codebase, conventions, and context. This is non-replicable at scale and creates durability.

4. **Model independence and risk mitigation**: As Anthropic's pricing, availability, or strategy shifts, customers controlling their own model stack (multi-model fallback, local fine-tuning, model swapping) gain optionality. This was a weakness; it becomes a strength.

**Timeline pressure:**

- **12 months**: Pricing pressure arrives as DIY custom tools and weaker competitors (Codeium, free Copilot) saturate the low-end market. Cursor's $20/seat Pro tier faces margin compression unless differentiation deepens.
- **24 months**: Agentic tools displace 50%+ of what Cursor sells today (code generation, basic refactoring). Founder-stage and early-career engineering teams no longer see the same ROI. Mid-market teams begin questioning whether to stay on Cursor or move to agent-forward workflows (e.g., Claude Projects for engineering).
- **36 months**: If Cursor remains positioned as an "IDE + code completion" tool, it becomes a margin-eroding commodity layer. TAM shrinks 30–40%. To survive, must shift to "team development operating system" positioning, bundling governance, reasoning, and compliance—or be acquired as a feature.

**PART C: WINNERS AND LOSERS (1–3 Year Horizon)**

**Winners:**
1. **Foundation models** (OpenAI, Anthropic, Meta): As code gets cheaper, total software demand rises; the cost curve benefits providers who own the underlying model, not the IDE layer. Pricing power consolidates at the model layer.
2. **Team governance and compliance layers**: Enterprises paying for audit, RBAC, and data residency. Non-commoditized, high switching costs.
3. **Agentic code-generation platforms** (Devin, Operator, Replit Agent): Agents displace IDE-centric tools by handling end-to-end tasks (write, test, deploy) rather than just code completion.

**Losers:**
1. **Junior and early-career software engineers**: Coding work that once justified a junior developer's salary (routine maintenance, boilerplate, simple features) becomes agent-handled. Wage and employment pressure in the 12–24 month window is real.
2. **IDE-layer-only competitors** (Codeium, Copilot's core positioning as code completion): Become commoditized within 24 months as agents and open models proliferate.
3. **Cursor, if it stays focused on individual code completion**: Without governance, reasoning, or team-level switching costs, Cursor looks like any other code-completion IDE extension by 2028.

**Cursor's position today**: Middling. It has better reasoning and IDE integration than Copilot but lacks governance, compliance, and team stickiness. It competes for marginal share in the IDE layer (mid-market, startups) but lacks defensibility against both incumbents (Copilot's enterprise bundling) and insurgents (agents). To win the 1–3 year horizon, Cursor must move up the stack toward team governance and reasoning infrastructure before agents commoditize the code-completion layer.

**PART D: JEVONS PARADOX ASSESSMENT**

Jevons Paradox states that as technological progress increases efficiency in resource use, total consumption of that resource tends to increase rather than decrease. The paradox does not guarantee all producers capture the surplus. As code becomes cheaper to produce, software demand expands—more features, more startups, more experimentation—but pricing power distributes unequally across the stack.

**Cursor sits on a spectrum between two economic outcomes:**

**Commodity Pressure (current risk):** As coding becomes cheaper, enterprises ask "why pay $35/seat for Cursor when we can build similar tooling in-house, or let an agent do it?" Total software volume expands, but Cursor's pricing power collapses. Margin approaches $0. This is the airline paradox: demand for flying increases, but pricing power stays flat or declines despite higher volume.

**Surplus Capture (path to defensibility):** If Cursor owns team governance, audit trails, and compliance—layers that become MORE valuable as code gets cheap—then the expansion in software demand flows through Cursor's platform. Switching costs compound. Margin holds or expands. This is the foundry paradox: demand for chips increases, and the foundry captures surplus because replicating the layer is expensive and slow.

**For Cursor to shift toward surplus capture:**

1. Embed governance, RBAC, and audit logs into the core platform by Q4 2026.
2. Prove that mid-market CTOs prefer Cursor's sovereignty (data residency, model choice) over Copilot/Microsoft bundling—requires case studies from 8–12 orgs by Q2 2027.
3. Position reasoning and cross-file understanding as the tool for senior engineers and architects, not junior developers. Agents will handle routine work; Cursor handles judgment calls. This narrows TAM but increases defensibility.
4. Publish multi-model strategy by Q3 2027 to de-risk Anthropic dependency.

**Without these moves, Jevons Paradox works against Cursor.** The market expands, but pricing collapses, and Cursor ends as a sub-$100M feature buried in a larger platform or abandoned for agents.

---

**Sources**

- [When Code Gets Cheap: What Comes After SaaS?](https://www.linkedin.com/pulse/when-code-gets-cheap-what-comes-after-saas-sean-o-neill-kfsve/) - Code Cost Curve framework and Value Stack analysis
- [Jevons Paradox on Wikipedia](https://en.wikipedia.org/wiki/Jevons_paradox) - Economic efficiency and resource consumption principle
- [Build vs Buy](https://www.linkedin.com/pulse/build-vs-buy-make-beer-taste-better-sean-o-neill/) - DIY threat assessment and build-vs-buy decision framework
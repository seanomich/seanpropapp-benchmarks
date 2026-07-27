The value stack represents the layered ecosystem where value is created and captured as software moves from foundational models through development tools to end-user applications—each layer capturing value based on switching cost, commoditization, and defensibility.

**Current Value Stack (Pre-Cursor at Scale)**

| Value Stack Layer | Current Player | Value Capture / Annual Spend | Cursor's Role Today |
|---|---|---|---|
| End Customer (Enterprise Developers) | Development teams at 50K+ organizations | $0 (value recipient, not payer) | Recipient of productivity gains |
| Internal IT / DIY Development | Enterprises building custom IDE tools | Variable (sunk labor cost) | Alternative to DIY for large orgs |
| Systems Integrators / Professional Services | Accenture, Deloitte, internal dev teams | $200M–$500M (implementation, customization) | Compression risk: less customization needed if IDE handles context |
| Vertical SaaS with Real Moats | Industry-specific development platforms (healthcare, fintech) | $1B–$2B (highly defensible) | No direct competition; complementary |
| System of Context (IDEs + AI Completion) | GitHub Copilot ($200M–$400M est ARR), JetBrains AI ($50M est), Claude for VS Code | $400M–$500M total (growing 40%+ YoY) | Direct competition for share within this layer |
| Focused Applications (AI-Native Startups) | Cursor, Windsurf, Replit Agent (early revenue) | $30M–$50M combined | Cursor's current position; emerging player |
| Foundation Models | OpenAI, Anthropic, Google (API revenue) | $2B–$5B (growing 100%+ YoY) | API consumption driver (pushes volume but doesn't capture value at IDE layer) |
| Cloud Infrastructure | AWS, Azure, GCP | $50B+ (commodity layer) | Indirect beneficiary of IDE adoption |

**Cursor's Position and Displacement**

Cursor sits in the "System of Context" layer (IDE-native AI completion), competing directly with GitHub Copilot for developer adoption and team/enterprise wallet share. Unlike Copilot (which captures value through Microsoft ecosystem lock-in), Cursor aims to displace value capture from single-vendor moats to multi-vendor optionality. The displacement is not complete—Copilot retains enterprise compliance credibility—but Cursor's model arbitrage undermines Copilot's pricing power for cost-sensitive mid-market and enterprise infrastructure teams.

**The Code Cost Curve Impact**

The Code Cost Curve (the cost to produce equivalent code output halving approximately every 12 months, driven by GenAI coding tools) compresses value across multiple layers simultaneously, but not uniformly.

**What gets cheaper for Cursor's prospects:** Context retrieval, multi-file indexing, and model integration are increasingly commoditized. Open-source tools (LlamaIndex, Vectara, local embedding models) now enable 50+-engineer teams to build internal IDE layers with superior context handling at sunk labor cost. Copilot's feature set (multi-file context, model selection) becomes replicable at engineering cost under $1M for enterprise DIY teams. This is not immediate risk (most orgs buy, not build), but timeline-dependent: by 2027–2028, proprietary context indexing erodes as a defensible moat.

**What gets MORE valuable:** IDE responsiveness, developer experience polish, and proprietary data about code patterns become harder to replicate. Cursor's 3M MAD and accumulated code-generation feedback create a reinforcement loop: more users generate better training data for context retrieval models and latency optimization. Model optionality itself becomes more valuable: as frontier models diverge (Claude dominates reasoning, GPT-4 excels at pattern matching, Gemini improves over time), enterprises demand programmatic switching to capture per-task model advantages. Cursor's multi-model orchestration layer is defensible if it improves with scale; a 50-engineer DIY team cannot access this network effect.

**Timeline pressure:** By end of 2027, DIY context retrieval closes 80% of capability gap at lower cost than Cursor subscription. By 2028, open-source agentic IDE frameworks (Devin clones, AI agent integration kits) let large organizations automate what Cursor sells as a premium feature. Cursor's defensibility depends on: (1) maintaining UX superiority over DIY alternatives (hard to defend; polish erodes over time), (2) building proprietary insights from code patterns that improve per-user quality (credible; network effect is real), (3) shifting to transaction/data value captures (API data licensing, enterprise insights) rather than pure SaaS subscription (high-risk pivot; requires different business model). Without a moat-shifting move, Cursor's value proposition erodes from "the best IDE" to "a cheaper IDE," compressing TAM from $4–6B (SAM) to est $2–3B by 2030.

**Winners and Losers (1–3 Year Horizon)**

**Winners:** Foundation model providers (OpenAI, Anthropic, Google) capture surplus through API volume and pricing competition—they compete aggressively, pricing power is ephemeral, but total consumption grows. Enterprises with internal AI infrastructure teams win: as code gets cheaper, they build internal IDEs optimized for their workflows and data, capturing what Cursor charges. Agentic IDE tools win: as code generation commoditizes, agents handling 30–50% of routine scaffolding and refactoring become table stakes, and platforms that integrate agents native win over text-only IDEs.

**Losers:** Professional Services and Systems Integrators (less custom development, lower billable hours). IDEs selling pure velocity without agent integration (Cursor loses if agents become the primary value). Developers whose economic value came from manual, repetitive coding (commoditization pressure on junior engineer demand and wages is real; Jevons Paradox may eventually expand total demand, but 1–3 year window shows labor displacement).

**Cursor's position:** Currently mid-pack between incumbent (Copilot) and insurgent (agentic tools). Cursor wins if it ships agent integration APIs and becomes the command center for autonomous workflows by 2027. Cursor loses if it remains a velocity-only IDE while agents handle autonomous refactoring; it becomes a feature of larger platforms rather than a platform itself.

**Jevons Paradox Assessment**

The Jevons Paradox (as a resource becomes cheaper, total consumption increases) predicts that cheaper code generation expands software development scope and total developer demand. The question is not whether demand grows, but who captures the surplus.

Cursor sits on a spectrum between surplus capture (like a foundry: demand rises, pricing power holds because the service is essential and hard to substitute) and commodity pressure (like airlines: demand rises but pricing power collapses because the service is interchangeable). Currently, Cursor is moving toward commodity pressure: as context retrieval and model switching become standard features across Copilot, JetBrains AI, and local tools, Cursor's willingness-to-pay erodes. Price-based competition intensifies; TAM growth (yes, more developers code) does not translate to revenue growth (per-developer spend falls).

To shift toward surplus capture, Cursor must own something essential and defensible: infrastructure that improves with scale (proprietary code-pattern analytics improving per-team quality), or transaction value (capturing value from where code goes, not just where it's written—deployment, testing, monitoring, governance). Remaining purely a productivity subscription in a commoditizing layer means revenue growth decouples from TAM growth by 2028.

**Sources**

- When Code Gets Cheap, What Comes After SaaS?: https://www.linkedin.com/pulse/when-code-gets-cheap-what-comes-after-saas-sean-o-neill-kfsve/ (Value stack, code cost curve, moat erosion)
- Build vs Buy: https://www.linkedin.com/pulse/build-vs-buy-make-beer-taste-better-sean-o-neill/ (DIY threat assessment)
- Jevons Paradox on Wikipedia: https://en.wikipedia.org/wiki/Jevons_paradox (Economic principle)
- Prior modules: Market Sizing & TAM, Competitive Landscape, Jobs To Be Done (Cursor positioning, competitive dynamics, ICP requirements)
- GitHub Copilot documentation (github.com/features/copilot) - Incumbent baseline
- Cursor public documentation (cursor.sh) - Current positioning and capabilities
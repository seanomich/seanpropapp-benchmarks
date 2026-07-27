The Value Stack is a layered view of where value is created and captured across the technology ecosystem serving software development teams - from end customers who buy productivity, through IDE and AI coding tools, foundation models, cloud infrastructure, and supporting services.

**Current Value Capture - Software Development Stack**

| Value Stack Layer | Current Player(s) | Annual Value Capture | Role in Cursor's Market |
|---|---|---|---|
| End Customer (Mid-market SaaS teams) | 25-150 engineer companies, $10M-$100M ARR | $0 (buyer, receives benefit via velocity) | Buyer; pays for developer productivity |
| Engineering Teams (internal) | Internal engineering staff | Salary component (indirect R&D cost) | End user; produces value from tools |
| IDE + AI Coding Tools | Cursor, GitHub Copilot, CodeWhisperer, JetBrains AI | $30-60M estimated (collective annual spend globally) | Cursor sits here; $20-50/seat/month |
| Foundational IDEs | VS Code, JetBrains (IntelliJ, PyCharm), Xcode | $200-300M estimated (bundled or standalone) | Infrastructure layer; Cursor fork or alternative |
| Foundation Models | OpenAI (Copilot), Anthropic, Google, Meta | $500M-$2B (collective inference costs) | Supplier layer; API costs 30-50% of SaaS tool margins |
| Cloud Infrastructure | AWS, GCP, Azure | $400-600M (portion allocated to code tools) | Underlying compute and storage |
| Systems Integrators / Professional Services | Accenture, Deloitte, local implementers | $100-150M (enterprise deployment/customization) | Deployment layer; shrinks as automation rises |
| Compliance / Governance Infrastructure | Auth providers (Okta, Auth0), audit platforms | $50-80M (standalone) | Table-stake for enterprise adoption |

**Cursor's Current Value Position**

Cursor occupies the "Focused Application / AI-native IDE" layer - specialized code generation and multi-file reasoning for mid-market teams. Current value capture: est $2-5M ARR from 5-10K paid seats at $20-40/month average. Cursor displaces GitHub Copilot's market share in the independent IDE segment (not the GitHub Enterprise bundled segment) and competes with JetBrains AI Assistant for feature parity among language-specific users.

**Cost Curve Impact on This Proposition**

The Code Cost Curve - the observed trend of the cost to produce equivalent code output halving approximately every 12 months, driven by GenAI coding tools - is compressing value across the software stack unevenly. [When Code Gets Cheap: What Comes After SaaS?](https://www.linkedin.com/pulse/when-code-gets-cheap-what-comes-after-saas-sean-o-neill-kfsve/)

**What gets cheaper for Cursor's prospects or competitors:**
Multi-file code generation and repository indexing. Today, Cursor's technical advantage over Copilot lies in persistent codebase context and agentic reasoning across files. Within 6-12 months, Copilot (backed by Microsoft's resources) and CodeWhisperer will ship equivalent capabilities. The infrastructure to build a competing IDE (developer experience, context window management, deployment) will cost 30-50% less in 12 months than today. Any well-resourced team can replicate Cursor's current feature set within 12-18 months.

**What gets MORE valuable:**
Governance, audit, and compliance infrastructure becomes essential as code generation scales. Customers need audit trails, SAML/SSO, SOC 2 compliance, and policy enforcement - these cannot be commoditized by cheaper code and are not easily replicated by competitors. Proprietary organizational knowledge (codebase patterns, architectural conventions, failure modes) becomes more valuable when embedded in Cursor's context and not easily ported. Agentic integration capability (stable API, programmatic access to multi-file reasoning) creates ecosystem lock-in that pure developer experience cannot. Data assets (team velocity benchmarks, code quality patterns, architecture anti-patterns) become valuable to customers and to foundation model providers.

**Timeline pressure:**
At month 6-12, Copilot's multi-file reasoning achieves feature parity. Cursor's primary Jobs To Be Done differentiation (solving complex multi-file architectural problems better than Copilot) begins to erode. At month 12-18, commodity IDE feature convergence drives pricing pressure from $20-50/seat to $10-15/seat. Cursor must have enterprise compliance infrastructure (SAML, audit logging, SOC 2 Type II) delivered and validated by month 18 or loses access to the $50K+ annual deal segment. At month 24-36, agentic API becomes the defensibility layer - companies that can integrate code generation programmatically and build ecosystem effects (plugins, data licensing, partner integrations) win; companies that remain standalone IDEs compete on price and lose.

**Winners and Losers (1-3 Year Horizon)**

**Winners:** Foundation model providers (OpenAI, Anthropic, Google) capture surplus through scale and continued training improvements - demand for code generation surges and pricing power holds due to indispensability. Cloud infrastructure providers (AWS, GCP, Azure) win via increased compute consumption. Companies that own governance and compliance layers (Cursor if it executes governance/API roadmap; broader governance vendors if Cursor doesn't) win by becoming table-stake and non-substitutable. Teams building agentic integration layers and ecosystems win through network effects and developer lock-in.

**Losers:** Standalone IDE vendors (JetBrains unless it aggressively platform-ifies; traditional Visual Studio if it doesn't evolve). Point-tool vendors focused on code generation alone (Copilot if it remains feature-first without governance/ecosystem). Professional services integrators (consulting, implementation services) lose as deployment costs and customization needs collapse. Developers whose primary value was mechanical code writing face wage pressure, reduced employment levels, and roles shifting to architecture and exception handling.

**Cursor's current position:** At significant risk of commoditization within 18-24 months if it remains a standalone IDE focused on developer experience. Feature differentiation is not durable. To be on the winning side, Cursor must shift from IDE to platform by delivering governance infrastructure plus agentic API plus ecosystem by month 18-24.

**Jevons Paradox Assessment**

Jevons Paradox is an economic principle stating that as technological progress increases the efficiency of resource use, total consumption of that resource tends to increase rather than decrease. [Wikipedia: Jevons Paradox](https://en.wikipedia.org/wiki/Jevons_paradox)

As code gets cheaper, total software development activity increases (more features, more projects, more companies building software). Total value created expands. But value capture diverges sharply based on what layer you own.

Surplus-capture economics: Companies that own governance, trust, and agentic integration see demand rise and pricing power hold because these layers become essential as volume scales. If Cursor owns audit logging and agentic API, it captures surplus as demand surges - customers cannot build these layers faster or cheaper than Cursor can maintain them.

Commodity-pressure economics: Companies that own point features see demand rise but pricing power collapse because the feature becomes interchangeable. If Cursor remains a multi-file IDE without governance, it competes on price as Copilot achieves parity - pricing pressure drives margins down to unsustainable levels.

**Critical Shift Required**

To capture surplus instead of facing commodity pressure, Cursor must transition from "AI-native IDE" to "governed development platform with agentic integration." This requires delivery of three non-negotiable elements by month 18-24: (1) Enterprise compliance (SAML, audit logging, SOC 2) that customers cannot build internally; (2) Stable, documented agentic API enabling AI-native product teams to integrate Cursor's capabilities; (3) Ecosystem and data licensing strategy creating network effects and data moats beyond feature parity.

Without all three, Cursor's long-term position is on the commodity-pressure side of the Jevons spectrum - higher volume, lower price, unsustainable unit economics.

**Sources**

- O'Neill, Sean, "When Code Gets Cheap, What Comes After SaaS?": https://www.linkedin.com/pulse/when-code-gets-cheap-what-comes-after-saas-sean-o-neill-kfsve/ (Code Cost Curve, value stack compression, moat defensibility)
- Jevons Paradox: https://en.wikipedia.org/wiki/Jevons_paradox
- Prior Cursor modules: Positioning Statement, Competitive Landscape, Market Sizing & TAM, Jobs To Be Done, Gap Analysis
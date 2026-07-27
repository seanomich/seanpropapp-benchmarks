The value stack represents a layered view of where value is created and captured in the technology ecosystem serving software development—from end-customer enterprises shipping faster to foundation model providers pricing inference.

**Current Value Chain for Enterprise Software Development**

| Value Stack Layer | Today's Players | Annual Value Capture | Cursor's Role | 24-Month Outlook |
|---|---|---|---|---|
| End Customer | Enterprises, startups, mid-market | Non-zero (they capture value) | Not yet embedded | Hold: selling to this layer |
| Internal IT / DIY | In-house platform teams | Opportunity cost (internal) | Threat if DIY cheaper | Loser: DIY scales if affordable |
| Systems Integrators | Accenture, Deloitte | $100-150B/yr | Enabler / neutral | Hold: SI benefits if faster dev |
| Vertical SaaS | Stripe, Figma, Linear | $50-100B/yr | Neutral/complementary | Hold: no direct compete |
| **Focused Applications** | **Copilot, JetBrains, Codeium** | **$2-5B/yr (est)** | **Cursor competes** | **Loser: commoditizes 12-24mo** |
| Horizontal Platforms | AWS, Azure, GCP | $150-200B/yr | Runs on cloud | Hold: no compete |
| Foundation Models | Anthropic, OpenAI, Meta | $10-50B/yr (2026 est) | Dependent (outsourced) | Winner: inference demand rises |
| Cloud Infrastructure | AWS, Azure, GCP | $300B+/yr | Passive consumer | Hold: structural cost |

Cursor's current position: Focused Application layer, competing on developer adoption against GitHub Copilot ($10/mo, 100M users) and JetBrains ($10/mo bundled). Value today flows from individuals and early SMB adoption, not enterprise end-customers.

**The Code Cost Curve and Cursor's Defensive Layers**

The Code Cost Curve—the trend that the cost to produce equivalent code output halves approximately every 12 months—compresses value across the stack unevenly. (See [When Code Gets Cheap: What Comes After SaaS?](https://www.linkedin.com/pulse/when-code-gets-cheap-what-comes-after-saas-sean-o-neill-kfsve/))

What gets cheaper: Autocomplete, boilerplate generation, and file-level suggestions become commodities within 12 months. GitHub and JetBrains will parity-match Cursor on raw coding speed; foundation models become cheaper, eroding Cursor's LLM-access advantage.

What gets MORE valuable: Persistent full-codebase context indexing and embedded agent orchestration become defensible as raw code generation commoditizes. The real job-to-be-done is organizational ROI (hire less, ship faster), not IDE speed.

Timeline pressure: By Q2 2027, Copilot will have matched Cursor's indexing and Anthropic will publish agent APIs. If Cursor has not proven $10K+ annual organizational revenue and API-first agent positioning by then, moat defensibility collapses within 36 months.

**Winners and Losers in the 1-3 Year Horizon**

Winners: Foundation model providers (inference demand rises as more code is generated); companies that own hiring/velocity ROI (if Cursor shifts positioning here, it wins; otherwise talent platforms win); embedded orchestration platforms (whoever controls agent coordination in CI/CD and code review).

Losers: Generalist IDEs (Visual Studio, JetBrains base) unless they adapt faster; individual contributors and junior developers (wage pressure, employment-hour compression as 40-60% of routine coding automates); custom internal DIY tooling (cheaper to buy than build).

Cursor sits in precarious ground: strong user adoption, weak buying-layer validation. Winner status requires proving organizational ROI with 10-15 VP Engineering buyers by Q4 2026, not just developer enthusiasm.

**Jevons Paradox: Surplus Capture vs. Commodity Pressure**

The Jevons Paradox states that as a resource becomes cheaper, total consumption increases, but not all producers capture the surplus. (See [Jevons paradox](https://en.wikipedia.org/wiki/Jevons_paradox))

Cursor faces two trajectories. In surplus-capture economics, it owns the orchestration protocol for human-AI code collaboration, and as code gets cheaper, demand for developer velocity rises, and Cursor captures that via $10K+ annual organizational licensing. In commodity-pressure economics, Cursor becomes a point tool in a race-to-the-bottom with Copilot and free alternatives, pricing collapses to parity ($10/mo or free), and surplus flows to model providers and cloud infrastructure.

To shift toward surplus capture requires three conditions by end of 2027: (1) proven organizational ROI (hiring avoidance, not IDE speed; validation by Q4 2026); (2) agent API ecosystem (Cursor as OS for human-AI coordination; ship Q1 2027); and (3) lock-in via codebase indexing depth that competitors cannot replicate at scale (proof with 5K+ mid-market customers at $50K+ ARR). Without these, Cursor remains commodity-pressure-bound and defensibility erodes within 36 months.

**Sources**
- Sean O'Neill, "When Code Gets Cheap, What Comes After SaaS?": https://www.linkedin.com/pulse/when-code-gets-cheap-what-comes-after-saas-sean-o-neill-kfsve/ (Code Cost Curve, value stack, moat erosion)
- Jevons Paradox: https://en.wikipedia.org/wiki/Jevons_paradox (economic principle, resource consumption dynamics)
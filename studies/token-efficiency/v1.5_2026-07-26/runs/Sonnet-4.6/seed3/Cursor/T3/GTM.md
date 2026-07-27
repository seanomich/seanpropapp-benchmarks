**GTM diagnosis:** Cursor must decide, within 6 months, whether to staff a dedicated enterprise sales motion or risk ceding the enterprise ARR that justifies its $9.25B valuation to GitHub Copilot and the M365 bundle.

**Current GTM baseline:** Cursor's dominant motion is product-led growth (PLG). Individual developers self-discover via GitHub, Hacker News, and developer community word-of-mouth, then trial the free tier and convert to Pro at $20/user/month. Team billing follows when Engineering Managers aggregate individually expensed seats. Business tier ($40/user/month) is the primary conversion product. Economic buyer at this level is the Engineering Manager; VP Eng/CTO enters only above est. 100 seats. Deal size: $5-50K ACV for team/SMB; cycle: days to 4 weeks. Public signal on named-account outbound, AE/SE motion, or enterprise channel strategy is thin.

**Initiative fit and GTM reconsideration:** The PLG motion fits the individual and team segments Cursor has already validated ($200M+ ARR, per Initial Framing). It does not fit the enterprise buyer. An enterprise deal requires a fundamentally different stack: a named Account Executive plus Solutions Engineer pair, security review support, legal redline capacity, and a Customer Success Manager to drive expansion. Gap Analysis rated enterprise GTM as XL effort, the most underestimated gap in the roadmap. The buyer mismatch is stark: PLG surfaces Engineering Managers who expense a tool; enterprise surfaces VP Eng/CTO/CISO who require SOC 2 documentation, VPC deployment confirmation, and a vendor SLA before a PO. These are different people, different channels, different sales cycles (days vs. 3-6 months), and different proof requirements. For an investor, this is the credibility question: Cursor cannot PLG to $600M+ ARR; a sales-assisted and then sales-led motion must layer on top within 12-18 months.

**Beachhead and deferrals:** The narrowest winning segment is growth-stage SaaS companies with 50-200 engineers, post-Series B, where the Engineering Manager is simultaneously buyer and daily user and can champion through light procurement (Crossing the Chasm, Geoffrey Moore). This segment has no CISO gate above 200 seats, no FedRAMP requirement, and no M365 EA lock-in. JTBD analysis confirmed a one-sprint velocity gain as the switching trigger. Win this segment completely before expanding.

Deferred segments:
- Regulated enterprise (fintech/health tech/government, 1,000+ seats): SOC 2 unconfirmed, VPC status unclear, FedRAMP not in progress. Entering before compliance ships burns sales cycles and creates expectation debt. Later, when SOC 2 and VPC are confirmed.
- Microsoft EA shops: procurement stalls at "why pay separately when Copilot is already in our EA?" Later, once third-party Composer benchmark data proves the multi-file gap and Microsoft-committed enterprises begin defecting.
- Offshore/nearshore dev firms: high seat volume but support cost per seat erodes unit economics at current ASP. Later, once Business tier pricing rises and a partner or reseller channel is established.

**Recommended motion and channels:** Motion-by-ACV (Wes Bush, Product-Led Growth): PLG for sub-$10K ACV; sales-assisted for $10-100K (EM-sourced, AE-closed); sales-led for $100K+ (named account, VP Eng/CTO/CISO economic buyer, 3-6 month cycle).

| Channel | AIDA Stage | Rationale |
|---|---|---|
| Developer community (GitHub, Hacker News, Discord, Reddit) | Awareness + Interest | Existing organic engine; zero CAC; SWE word-of-mouth is primary acquisition source today |
| Technical content and SEO (engineering blog, YouTube walkthroughs, Composer benchmark data) | Interest + Desire | Converts curiosity to trial; benchmark content closes the Copilot objection and supports premium pricing |
| Partner integrations (GitHub, Slack, Jira, MCP ecosystem) | Desire + Action | Embeds Cursor in existing workflows; reduces switching friction; surfaces Platform Lead persona |

Messaging hook by segment: Growth-stage SaaS EM: "One sprint to verify. No IT approval required." Enterprise VP Eng/CTO: "Board-verifiable velocity metrics with enterprise compliance that closes procurement before the board review." CISO: "SOC 2 Type II, privacy mode with no-training opt-out, VPC deployment. Review our audit documentation today."

**Whole-product readiness:** Using Geoffrey Moore's Whole Product framework (Geoffrey Moore, Crossing the Chasm), the enterprise path requires the following in rank order, most critical first:

1. SOC 2 Type II certification: active audit must begin now; this is the single gate blocking enterprise deals above est. 200 seats, per CISO interviews in the Discovery Plan module
2. VPC deployment option: required for regulated sectors; status unclear as of mid-2025; must confirm before any enterprise GTM launch
3. Enterprise legal and security documentation package: DPA, BAA where applicable, vendor risk questionnaire pre-fills; reduces CISO review cycle from months to weeks
4. Stable MCP SDK with enterprise SLA: unlocks Platform Lead persona and deepens switching costs via ecosystem integrations
5. Dedicated Customer Success Manager tier: enterprise expansion from $200K to $480K+ ACV requires a human relationship to drive rollout and prove ROI at quarterly business reviews
6. AE/SE sales team with ICP-matched territories: 4-6 quota-carrying AEs and 2-3 SEs required to address 50+ named accounts within 12 months; enterprise motion cannot self-serve
7. Reference customer program: 3-5 referenceable logos in the growth-stage SaaS ICP; Marcus Chen (VP Eng, Series C SaaS, from Customer Quotes module) is the prototype

**Leading indicators and first moves:**

First moves (12 weeks):
- Commission SOC 2 Type II audit: contract with a qualified auditor (or Vanta-accelerated); this gates the entire enterprise motion
- Ship enterprise pricing page and legal documentation package: DPA, MSA template, vendor risk questionnaire pre-fill; reduces deal friction before AEs are hired
- Hire first 2 enterprise AEs and 1 SE: ICP-matched (former Copilot or JetBrains AE, developer tools background); onboard onto named account lists within the growth-stage SaaS beachhead
- Publish Composer benchmark case study: one rigorously documented before/after sprint velocity example with a referenceable logo; this is the proof asset that closes the Copilot objection and supports the Business-to-Enterprise pricing step-up

Leading indicators with thresholds:
- SOC 2 audit contracted by week 8: binary gate; not started by week 8 is a red flag on execution credibility
- 5+ enterprise pipeline deals ($100K+ ACV) created in first 90 days by new AEs: early signal that the outbound motion generates qualified demand
- EM-to-Business-tier conversion rate above 15% of PLG-sourced teams: signals PLG engine is feeding the sales-assisted tier at scale
- NRR on first 10 enterprise accounts exceeds 110% at the 6-month mark: early signal of expansion potential justifying the $480+/yr ARPU thesis from Unit Economics

**Pitfalls:**

1. Spreading channels before the beachhead is won: developer community plus content plus paid acquisition plus partner channel simultaneously disperses attention and inflates CAC before unit economics are validated
2. Hiring enterprise AEs before whole-product readiness: AEs cannot close deals that stall at SOC 2 or VPC review; premature sales hiring burns $2-4M in loaded comp with zero closed pipeline
3. ACV mismatch in motion design: routing a 500-seat enterprise deal through PLG self-serve, or sending an AE to a 10-seat SMB deal, destroys unit economics in both directions; routing rules must be hard, not judgment calls
4. Scaling paid acquisition before NRR data exists: if early cohort churn exceeds 15% annually, paid CAC payback periods exceed 24 months and the growth engine is structurally unprofitable
5. Copying GitHub Copilot's enterprise motion: Copilot's distribution is M365 bundling and Microsoft SA relationships, neither of which is replicable; Cursor must build its own enterprise channel from zero and play to its PLG-to-team conversion strength
6. Launching the Enterprise SKU before SOC 2 ships: selling an enterprise SLA before the audit completes creates contractual exposure and CISO credibility loss that is difficult to recover from; sequence is compliance first, Enterprise SKU second

**Sources**

GTM strategy and frameworks:
- [Crossing the Chasm - Geoffrey Moore](https://www.amazon.com/Crossing-Chasm-Marketing-High-Tech-Mainstream/dp/0062292986) - Beachhead concentration, segment deferral logic, Whole Product framework applied throughout
- [Product-Led Growth - Wes Bush](https://productled.com/book) - Motion-by-ACV framing, PLG vs. sales-led threshold logic
- [Traction - Gabriel Weinberg and Justin Mares](https://www.amazon.com/Traction-Startup-Achieve-Explosive-Customer/dp/1591848369) - Bullseye channel prioritization framework
- Prior modules (ICP, JTBD, Competitive Landscape, Gap Analysis, Unit Economics, Moat Deep Dive) - Evidence basis for beachhead selection, whole-product gaps, motion-by-ACV thresholds, and leading indicator design
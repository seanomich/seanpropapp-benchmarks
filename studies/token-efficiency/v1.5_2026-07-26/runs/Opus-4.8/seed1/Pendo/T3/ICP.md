**ICP Definition**
Ideal target organization: mid-market to enterprise software organizations (est 200–5,000 employees) with dedicated product and engineering functions shipping continuously, English-first in North America and EMEA, already buying commercial SaaS for product analytics, DAP, or feature management. Maturity: past product-market fit, running a build-measure-learn loop but stitching it from point tools. Best fit are digital-native and software-led firms; secondary fit is enterprise non-tech digital teams (banks, retail, healthcare).
Trigger events: a botched release/rollback exposing weak progressive-delivery controls; a renewal of a standalone flag or analytics contract; a "consolidate vendors" mandate from a new CPO/CTO; a shift to experimentation-driven roadmaps; M&A or platform re-architecture.
Budget holder: split, which is the core risk. Engineering budget (VP Eng/CTO) funds LaunchDarkly; product/CS budget (CPO/VP Product) funds Pendo. No single buyer owns both today, so cross-sell needs multi-threaded selling.

**Personas Table**

| Persona (Role, Buy Influence H/M/L) | Key Jobs & Pain Points | Pendo Fit (1-5) |
|---|---|---|
| VP Engineering / CTO (H) | Ship safely, control rollouts, reduce incident blast radius; pain: flag sprawl, no link between release and user impact | 4 - core LaunchDarkly buyer; Pendo adds outcome visibility but not their native budget |
| CPO / VP Product (H) | Tie features to adoption and retention; pain: ships blind, cannot measure feature ROI or guide users post-launch | 5 - core Pendo buyer and the natural champion for the combined loop |
| Director of Product Analytics / Growth (M) | Run experiments, prove lift, instrument funnels; pain: experimentation split across flags and analytics tools | 5 - strongest beneficiary of unified flags + analytics + experimentation |
| VP Customer Success / Digital Adoption Lead (M) | Drive onboarding, reduce churn via in-app guidance; pain: reactive, no feature-level signal | 4 - established Pendo DAP value; weaker tie to LaunchDarkly |
| Platform/DevEx Engineer (M) | Integrate flags via SDKs/APIs into CI/CD; pain: governance, audit, flag lifecycle | 4 - heavy LaunchDarkly programmatic user; Pendo SDK relevance is secondary |
| Procurement / Vendor Consolidation Lead (M) | Cut tool count, leverage spend; pain: overlapping contracts | 3 - enabler of bundle economics, not a value champion |

Agentic/Integration assessment: the Platform/DevEx engineer is the live programmatic persona today (flag evaluation via SDKs, IaC, audit APIs). The emerging "Agentic Tool Builder" within 12 months is real but early: AI coding agents and CI bots that toggle flags, gate autonomous deployments, and run agent-driven experiments. LaunchDarkly's "AI configs" position it here; relevance is medium-rising, not yet a budget driver. Confidence: moderate, demo-stage more than at-scale.

**Who Are We Missing?**
The internal thesis over-indexes on a single unified buyer. In reality budget is fragmented (engineering vs product), so attach rates may disappoint without a named cross-functional sponsor (often a CTPO or platform team). Overlooked adjacents: SRE/platform-engineering buyers who own release safety, and enterprise architecture/governance teams in regulated firms who can block on data-residency and audit grounds even when practitioners want the tools. We may also overstate mid-market willingness to pay premium combined pricing when open-source flags (Unleash, Flagsmith) plus a cheaper analytics tool cover "good enough."

Sources
- Jobs To Be Done: https://hbr.org/2016/09/know-your-customers-jobs-to-be-done - persona jobs and pain framing
- [LaunchDarkly](https://launchdarkly.com), [Pendo](https://pendo.io) - buyer/role positioning (marketing sources, treated with skepticism)